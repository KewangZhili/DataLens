package com.datalens.controller;

import com.datalens.dto.SchemaOverview;
import com.datalens.dto.TableInfo;
import com.datalens.service.SchemaService;
import org.springframework.web.bind.annotation.*;

import java.sql.SQLException;

@RestController
@RequestMapping("/api/schema")
public class SchemaController {

    private final SchemaService schemaService;

    public SchemaController(SchemaService schemaService) {
        this.schemaService = schemaService;
    }

    @GetMapping("/{connectionId}")
    public SchemaOverview overview(@PathVariable String connectionId) throws SQLException {
        return schemaService.getOverview(connectionId);
    }

    @GetMapping("/{connectionId}/tables/{schema}/{table}")
    public TableInfo tableDetail(
            @PathVariable String connectionId,
            @PathVariable String schema,
            @PathVariable String table) throws SQLException {
        return schemaService.getTableInfo(connectionId, schema, table);
    }
}
