package com.datalens.dto;

public record ColumnMeta(
        String name,
        String type,
        int size,
        boolean nullable,
        boolean primaryKey
) {}
