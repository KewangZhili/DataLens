package com.datalens.dto;

import java.util.List;

public record SchemaOverview(
        String connectionId,
        String databaseName,
        String databaseProduct,
        String databaseVersion,
        List<SchemaGroup> schemas
) {}
