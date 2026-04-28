package com.datalens.exception;

public class ConnectionNotFoundException extends RuntimeException {
    public ConnectionNotFoundException(String id) {
        super("Connection not found: " + id);
    }
}
