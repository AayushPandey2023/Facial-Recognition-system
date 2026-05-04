package com.SmartAttendanceSystem.Project.repositories;

import com.SmartAttendanceSystem.Project.model.AttendanceLog;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface AttendanceLogRepository extends JpaRepository<AttendanceLog,Long> {
}
