package com.datalens.dto;

import jakarta.validation.constraints.NotBlank;

public record ConnectionRequest(
        @NotBlank String name,
        @NotBlank String type,
        @NotBlank String host,
        int port,
        String database,
        String username,
        String password,
        String filePath
) {}
