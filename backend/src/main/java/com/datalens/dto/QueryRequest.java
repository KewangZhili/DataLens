package com.datalens.dto;

import jakarta.validation.constraints.NotBlank;

public record QueryRequest(
        @NotBlank String connectionId,
        @NotBlank String sql,
        int limit
) {
    public QueryRequest {
        if (limit <= 0) limit = 100;
    }
}
