package com.datalens.controller;

import com.datalens.dto.ConnectionInfo;
import com.datalens.dto.ConnectionRequest;
import com.datalens.service.ConnectionService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/connections")
public class ConnectionController {

    private final ConnectionService connectionService;

    public ConnectionController(ConnectionService connectionService) {
        this.connectionService = connectionService;
    }

    @PostMapping
    @ResponseStatus(HttpStatus.CREATED)
    public ConnectionInfo connect(@Valid @RequestBody ConnectionRequest request) {
        return connectionService.connect(request);
    }

    @GetMapping
    public List<ConnectionInfo> list() {
        return connectionService.listAll();
    }

    @GetMapping("/{id}")
    public ConnectionInfo get(@PathVariable String id) {
        return connectionService.getInfo(id);
    }

    @DeleteMapping("/{id}")
    @ResponseStatus(HttpStatus.NO_CONTENT)
    public void disconnect(@PathVariable String id) {
        connectionService.disconnect(id);
    }
}
