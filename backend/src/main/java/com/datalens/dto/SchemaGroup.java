package com.datalens.dto;

import java.util.List;

public record SchemaGroup(
        String name,
        List<TableSummary> tables,
        List<TableSummary> views
) {}
