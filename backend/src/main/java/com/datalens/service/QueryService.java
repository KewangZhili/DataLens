package com.datalens.service;

import com.datalens.dto.ColumnMeta;
import com.datalens.dto.QueryResult;
import org.springframework.stereotype.Service;

import java.sql.*;
import java.util.*;

@Service
public class QueryService {

    private final ConnectionService connectionService;

    public QueryService(ConnectionService connectionService) {
        this.connectionService = connectionService;
    }

    public QueryResult execute(String connectionId, String sql, int limit) throws SQLException {
        var ds = connectionService.getDataSource(connectionId);
        long start = System.currentTimeMillis();

        try (Connection conn = ds.getConnection();
             Statement stmt = conn.createStatement()) {

            stmt.setMaxRows(limit);

            boolean hasResultSet = stmt.execute(sql);
            long elapsed = System.currentTimeMillis() - start;

            if (hasResultSet) {
                return buildResultSet(stmt.getResultSet(), sql, elapsed);
            } else {
                int updateCount = stmt.getUpdateCount();
                return new QueryResult(
                        List.of(new ColumnMeta("affected_rows", "INTEGER", 0, false, false)),
                        List.of(Map.of("affected_rows", updateCount)),
                        1,
                        elapsed,
                        sql
                );
            }
        }
    }

    private QueryResult buildResultSet(ResultSet rs, String sql, long elapsed) throws SQLException {
        ResultSetMetaData rsMeta = rs.getMetaData();
        int colCount = rsMeta.getColumnCount();

        List<ColumnMeta> columns = new ArrayList<>();
        for (int i = 1; i <= colCount; i++) {
            columns.add(new ColumnMeta(
                    rsMeta.getColumnLabel(i),
                    rsMeta.getColumnTypeName(i),
                    rsMeta.getColumnDisplaySize(i),
                    rsMeta.isNullable(i) == ResultSetMetaData.columnNullable,
                    false
            ));
        }

        List<Map<String, Object>> rows = new ArrayList<>();
        while (rs.next()) {
            Map<String, Object> row = new LinkedHashMap<>();
            for (int i = 1; i <= colCount; i++) {
                Object val = rs.getObject(i);
                row.put(rsMeta.getColumnLabel(i), val != null ? val.toString() : null);
            }
            rows.add(row);
        }

        return new QueryResult(columns, rows, rows.size(), elapsed, sql);
    }
}
