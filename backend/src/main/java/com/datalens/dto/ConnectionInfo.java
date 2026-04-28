package com.datalens.dto;

public record ConnectionInfo(
        String id,
        String name,
        String type,
        String host,
        int port,
        String database,
        boolean connected
) {}
