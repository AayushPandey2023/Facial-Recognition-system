package com.SmartAttendanceSystem.Project.services;

import com.SmartAttendanceSystem.Project.model.AttendanceLog;
import com.SmartAttendanceSystem.Project.model.Device;
import com.SmartAttendanceSystem.Project.model.User;
import com.SmartAttendanceSystem.Project.repositories.AttendanceLogRepository;
import com.SmartAttendanceSystem.Project.repositories.UserRepository;
import lombok.AllArgsConstructor;
import org.springframework.stereotype.Service;


@Service
@AllArgsConstructor
public class AttendanceService {
    private final UserRepository userRepository;
    private final AttendanceLogRepository attendanceLogRepository;
    private final NetworkService networkService;

    public AttendanceLog processAttendance(Long userId) {
        // 1. Fetch User (Assume Python already verified the face and sent us the User ID)
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new RuntimeException("User not found with ID: " + userId));

        // 2. Check Network for any of the user's registered devices
        boolean isDeviceOnNetwork = false;

        if (user.getDevices() != null) {
            for (Device device : user.getDevices()) {
                if (networkService.isMacAddressConnected(device.getMacAddress())) {
                    isDeviceOnNetwork = true;
                    break; // Stop searching once we find a match
                }
            }
        }

        // 3. Log the attempt
        AttendanceLog log = new AttendanceLog();
        log.setUser(user);

        if (isDeviceOnNetwork) {
            log.setStatus("SUCCESS");
        } else {
            log.setStatus("FAILED_NETWORK");
        }

        return attendanceLogRepository.save(log);
    }
}
