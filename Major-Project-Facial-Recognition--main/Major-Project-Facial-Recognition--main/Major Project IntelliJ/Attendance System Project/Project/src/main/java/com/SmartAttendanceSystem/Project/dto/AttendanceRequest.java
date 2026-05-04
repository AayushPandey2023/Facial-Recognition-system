package com.SmartAttendanceSystem.Project.dto;

import lombok.Data;

@Data
public class AttendanceRequest {
    // This is the exact piece of data your Python script will send after a face match
    private Long userId;
}
