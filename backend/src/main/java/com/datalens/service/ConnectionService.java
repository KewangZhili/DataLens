package com.datalens.service;

import com.datalens.dto.ConnectionInfo;
import com.datalens.dto.ConnectionRequest;
import com.datalens.exception.ConnectionNotFoundException;
import com.zaxxer.hikari.HikariConfig;
import com.zaxxer.hikari.HikariDataSource;
import org.springframework.stereotype.Service;

import javax.sql.DataSource;
import java.sql.Connection;
import java.sql.SQLException;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

@Service
public class ConnectionService {

    private final Map<String, ManagedConnection> connections = new ConcurrentHashMap<>();

    public ConnectionInfo connect(ConnectionRequest req) {
        String id = UUID.randomUUID().toString().substring(0, 8);
        String jdbcUrl = buildJdbcUrl(req);

        HikariConfig config = new HikariConfig();
        config.setJdbcUrl(jdbcUrl);
        if (req.username() != null && !req.username().isBlank()) {
            config.setUsername(req.username());
        }
        if (req.password() != null && !req.password().isBlank()) {
            config.setPassword(req.password());
        }
        config.setMaximumPoolSize(5);
        config.setMinimumIdle(1);
        config.setConnectionTimeout(10_000);
        config.setPoolName("datalens-" + id);

        HikariDataSource ds = new HikariDataSource(config);

        try (Connection test = ds.getConnection()) {
            // validate connectivity
        } catch (SQLException e) {
            ds.close();
            throw new IllegalArgumentException("Failed to connect: " + e.getMessage());
        }

        String dbName = req.database() != null ? req.database() : req.filePath();
        connections.put(id, new ManagedConnection(id, req.name(), req.type(), req.host(), req.port(), dbName, ds));

        return toInfo(id);
    }

    public List<ConnectionInfo> listAll() {
        return connections.keySet().stream().map(this::toInfo).toList();
    }

    public void disconnect(String id) {
        ManagedConnection mc = connections.remove(id);
        if (mc == null) throw new ConnectionNotFoundException(id);
        mc.dataSource().close();
    }

    public DataSource getDataSource(String id) {
        ManagedConnection mc = connections.get(id);
        if (mc == null) throw new ConnectionNotFoundException(id);
        return mc.dataSource();
    }

    public ConnectionInfo getInfo(String id) {
        if (!connections.containsKey(id)) throw new ConnectionNotFoundException(id);
        return toInfo(id);
    }

    private ConnectionInfo toInfo(String id) {
        ManagedConnection mc = connections.get(id);
        boolean alive = false;
        try (Connection c = mc.dataSource().getConnection()) {
            alive = c.isValid(2);
        } catch (Exception ignored) {}

        return new ConnectionInfo(id, mc.name(), mc.type(), mc.host(), mc.port(), mc.database(), alive);
    }

    private String buildJdbcUrl(ConnectionRequest req) {
        return switch (req.type().toLowerCase()) {
            case "postgresql", "postgres" ->
                    "jdbc:postgresql://%s:%d/%s".formatted(req.host(), req.port(), req.database());
            case "mysql" ->
                    "jdbc:mysql://%s:%d/%s?allowPublicKeyRetrieval=true&useSSL=false".formatted(req.host(), req.port(), req.database());
            case "mariadb" ->
                    "jdbc:mariadb://%s:%d/%s".formatted(req.host(), req.port(), req.database());
            case "sqlite" ->
                    "jdbc:sqlite:%s".formatted(req.filePath() != null ? req.filePath() : req.database());
            case "h2" ->
                    "jdbc:h2:%s".formatted(req.filePath() != null ? req.filePath() : "mem:" + req.database());
            default -> throw new IllegalArgumentException("Unsupported database type: " + req.type());
        };
    }

    private record ManagedConnection(
            String id, String name, String type, String host, int port, String database, HikariDataSource dataSource
    ) {}
}
