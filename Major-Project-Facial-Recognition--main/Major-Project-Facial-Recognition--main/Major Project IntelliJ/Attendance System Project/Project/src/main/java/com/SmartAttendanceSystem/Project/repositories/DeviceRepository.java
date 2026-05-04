package com.SmartAttendanceSystem.Project.repositories;

import org.springframework.data.jpa.repository.JpaRepository;
import com.SmartAttendanceSystem.Project.model.Device;
import org.springframework.stereotype.Repository;

import java.util.Optional;

@Repository
public interface DeviceRepository extends JpaRepository<Device, Long> {
    // Spring Boot reads the method name and automatically writes the SQL:
    // SELECT * FROM devices WHERE mac_address = ?
    Optional<Device> findByMacAddress(String macAddress);

    boolean existsByMacAddress(String macAddress);
}
