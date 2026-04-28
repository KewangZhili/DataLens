package com.datalens.service;

import com.datalens.dto.*;
import org.springframework.stereotype.Service;

import java.sql.*;
import java.util.*;

@Service
public class SchemaService {

    private final ConnectionService connectionService;

    public SchemaService(ConnectionService connectionService) {
        this.connectionService = connectionService;
    }

    public SchemaOverview getOverview(String connectionId) throws SQLException {
        var ds = connectionService.getDataSource(connectionId);
        try (Connection conn = ds.getConnection()) {
            DatabaseMetaData meta = conn.getMetaData();
            String product = meta.getDatabaseProductName();
            String version = meta.getDatabaseProductVersion();
            String catalog = conn.getCatalog();

            List<String> schemaNames = getSchemaNames(meta, product);
            List<SchemaGroup> groups = new ArrayList<>();

            for (String schema : schemaNames) {
                List<TableSummary> tables = new ArrayList<>();
                List<TableSummary> views = new ArrayList<>();

                String schemaParam = isSchemaBasedDb(product) ? schema : null;
                String catalogParam = isSchemaBasedDb(product) ? null : catalog;

                try (ResultSet rs = meta.getTables(catalogParam, schemaParam, "%", new String[]{"TABLE", "VIEW"})) {
                    while (rs.next()) {
                        String tName = rs.getString("TABLE_NAME");
                        String tType = rs.getString("TABLE_TYPE");
                        String tSchema = rs.getString("TABLE_SCHEM");
                        if (isSystemTable(product, tSchema, tName)) continue;

                        TableSummary ts = new TableSummary(schema, tName, tType);
                        if ("VIEW".equalsIgnoreCase(tType)) {
                            views.add(ts);
                        } else {
                            tables.add(ts);
                        }
                    }
                }

                if (!tables.isEmpty() || !views.isEmpty()) {
                    groups.add(new SchemaGroup(schema, tables, views));
                }
            }

            return new SchemaOverview(connectionId, catalog, product, version, groups);
        }
    }

    public TableInfo getTableInfo(String connectionId, String schema, String tableName) throws SQLException {
        var ds = connectionService.getDataSource(connectionId);
        try (Connection conn = ds.getConnection()) {
            DatabaseMetaData meta = conn.getMetaData();
            String product = meta.getDatabaseProductName();

            String schemaParam = isSchemaBasedDb(product) ? schema : null;
            String catalogParam = isSchemaBasedDb(product) ? null : conn.getCatalog();

            Set<String> pkColumns = new HashSet<>();
            try (ResultSet rs = meta.getPrimaryKeys(catalogParam, schemaParam, tableName)) {
                while (rs.next()) pkColumns.add(rs.getString("COLUMN_NAME"));
            }

            List<ColumnMeta> columns = new ArrayList<>();
            try (ResultSet rs = meta.getColumns(catalogParam, schemaParam, tableName, "%")) {
                while (rs.next()) {
                    String colName = rs.getString("COLUMN_NAME");
                    columns.add(new ColumnMeta(
                            colName,
                            rs.getString("TYPE_NAME"),
                            rs.getInt("COLUMN_SIZE"),
                            rs.getInt("NULLABLE") == DatabaseMetaData.columnNullable,
                            pkColumns.contains(colName)
                    ));
                }
            }

            List<IndexInfo> indexes = new ArrayList<>();
            try (ResultSet rs = meta.getIndexInfo(catalogParam, schemaParam, tableName, false, true)) {
                while (rs.next()) {
                    String idxName = rs.getString("INDEX_NAME");
                    if (idxName == null) continue;
                    indexes.add(new IndexInfo(idxName, rs.getString("COLUMN_NAME"), !rs.getBoolean("NON_UNIQUE")));
                }
            }

            List<ForeignKeyInfo> fks = new ArrayList<>();
            try (ResultSet rs = meta.getImportedKeys(catalogParam, schemaParam, tableName)) {
                while (rs.next()) {
                    fks.add(new ForeignKeyInfo(
                            rs.getString("FK_NAME"),
                            rs.getString("FKCOLUMN_NAME"),
                            rs.getString("PKTABLE_NAME"),
                            rs.getString("PKCOLUMN_NAME")
                    ));
                }
            }

            String tableType = "TABLE";
            try (ResultSet rs = meta.getTables(catalogParam, schemaParam, tableName, null)) {
                if (rs.next()) tableType = rs.getString("TABLE_TYPE");
            }

            return new TableInfo(schema, tableName, tableType, columns, indexes, fks, -1);
        }
    }

    private List<String> getSchemaNames(DatabaseMetaData meta, String product) throws SQLException {
        List<String> names = new ArrayList<>();

        if (product.toLowerCase().contains("sqlite")) {
            names.add("main");
            return names;
        }

        try (ResultSet rs = meta.getSchemas()) {
            while (rs.next()) {
                String s = rs.getString("TABLE_SCHEM");
                if (!isSystemSchema(product, s)) names.add(s);
            }
        }

        if (names.isEmpty()) {
            try (ResultSet rs = meta.getCatalogs()) {
                while (rs.next()) names.add(rs.getString("TABLE_CAT"));
            }
        }

        if (names.isEmpty()) names.add("default");
        return names;
    }

    private boolean isSchemaBasedDb(String product) {
        String p = product.toLowerCase();
        return p.contains("postgresql") || p.contains("h2");
    }

    private boolean isSystemSchema(String product, String schema) {
        if (schema == null) return false;
        String s = schema.toLowerCase();
        return s.equals("information_schema") || s.equals("pg_catalog") || s.equals("pg_toast")
                || s.equals("mysql") || s.equals("performance_schema") || s.equals("sys");
    }

    private boolean isSystemTable(String product, String schema, String table) {
        if (table == null) return false;
        String t = table.toLowerCase();
        return t.startsWith("sqlite_") || t.startsWith("pg_") || t.startsWith("sql_");
    }
}
