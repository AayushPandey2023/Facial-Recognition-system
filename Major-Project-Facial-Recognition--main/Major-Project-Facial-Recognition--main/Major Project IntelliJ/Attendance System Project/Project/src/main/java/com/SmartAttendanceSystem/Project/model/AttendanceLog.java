package com.SmartAttendanceSystem.Project.model;


import jakarta.persistence.*;
import lombok.*;

import java.time.LocalDateTime;

@Entity
@Table(name = "attendance_logs")
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class AttendanceLog {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id", nullable = false)
    private User user;

    @Column(nullable = false)
    private LocalDateTime timestamp;

    @Column(nullable = false)
    private String status; // e.g., "SUCCESS", "FAILED_NETWORK", "FAILED_FACE"

    // Automatically stamps the exact time right before saving to the database
    @PrePersist
    protected void onCreate() {
        this.timestamp = LocalDateTime.now();
    }
}
