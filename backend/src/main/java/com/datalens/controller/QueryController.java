package com.datalens.controller;

import com.datalens.dto.QueryRequest;
import com.datalens.dto.QueryResult;
import com.datalens.service.QueryService;
import jakarta.validation.Valid;
import org.springframework.web.bind.annotation.*;

import java.sql.SQLException;

@RestController
@RequestMapping("/api/query")
public class QueryController {

    private final QueryService queryService;

    public QueryController(QueryService queryService) {
        this.queryService = queryService;
    }

    @PostMapping
    public QueryResult execute(@Valid @RequestBody QueryRequest request) throws SQLException {
        return queryService.execute(request.connectionId(), request.sql(), request.limit());
    }
}
