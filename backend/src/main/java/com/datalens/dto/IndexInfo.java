package com.datalens.dto;

public record IndexInfo(
        String name,
        String columnName,
        boolean unique
) {}
