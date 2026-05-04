package com.SmartAttendanceSystem.Project.services;

import com.SmartAttendanceSystem.Project.repositories.UserRepository;
import com.SmartAttendanceSystem.Project.model.*;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
public class UserService {
    private final UserRepository userRepository;

    public User registerUser(User user) {
        // This ensures the bidirectional relationship is linked properly
        // before saving to the database so the foreign keys populate correctly.
        if (user.getDevices() != null) {
            user.getDevices().forEach(device -> device.setUser(user));
        }
        return userRepository.save(user);
    }
}
