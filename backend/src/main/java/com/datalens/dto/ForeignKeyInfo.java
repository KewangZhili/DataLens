package com.datalens.dto;

public record ForeignKeyInfo(
        String name,
        String columnName,
        String referencedTable,
        String referencedColumn
) {}
