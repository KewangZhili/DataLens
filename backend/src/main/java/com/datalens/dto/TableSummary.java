package com.datalens.dto;

public record TableSummary(
        String schema,
        String name,
        String type
) {}
