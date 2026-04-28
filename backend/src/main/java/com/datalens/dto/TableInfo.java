package com.datalens.dto;

import java.util.List;

public record TableInfo(
        String schema,
        String name,
        String type,
        List<ColumnMeta> columns,
        List<IndexInfo> indexes,
        List<ForeignKeyInfo> foreignKeys,
        long estimatedRowCount
) {}
