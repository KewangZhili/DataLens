package com.datalens.dto;

import java.util.List;
import java.util.Map;

public record QueryResult(
        List<ColumnMeta> columns,
        List<Map<String, Object>> rows,
        int rowCount,
        long executionTimeMs,
        String sql
) {}
