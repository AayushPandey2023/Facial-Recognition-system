package com.SmartAttendanceSystem.Project.repositories;

import com.SmartAttendanceSystem.Project.model.*;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface UserRepository extends JpaRepository<User,Long> {

}
