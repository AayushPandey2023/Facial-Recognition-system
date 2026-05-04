package com.SmartAttendanceSystem.Project.controllers;

import com.SmartAttendanceSystem.Project.dto.AttendanceRequest;
import com.SmartAttendanceSystem.Project.model.AttendanceLog;
import com.SmartAttendanceSystem.Project.services.AttendanceService;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

@RestController
@RequestMapping("/api/attendance")
@RequiredArgsConstructor
public class AttendanceController {
    private final AttendanceService attendanceService;

    // Python will send a POST request to: http://localhost:8080/api/attendance/verify
    @PostMapping("/verify")
    public ResponseEntity<AttendanceLog> verifyAttendance(@RequestBody AttendanceRequest request) {

        // Pass the user ID from Python into our core 2FA logic
        AttendanceLog result = attendanceService.processAttendance(request.getUserId());
        return ResponseEntity.ok(result);
    }
}
