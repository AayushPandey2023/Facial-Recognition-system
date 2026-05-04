package com.SmartAttendanceSystem.Project.services;

import org.springframework.stereotype.Service;

import java.io.BufferedReader;
import java.io.InputStreamReader;


@Service
public class NetworkService {

    public boolean isMacAddressConnected(String targetMacAddress) {
        if (targetMacAddress == null || targetMacAddress.trim().isEmpty()) {
            return false;
        }

        // Normalize the MAC address so "a1-b2" matches "A1:B2"
        String normalizedTarget = targetMacAddress.toLowerCase().replace("-", ":");

        try {
            // "arp -a" is the command prompt instruction to list all devices currently talking to your server/laptop
            ProcessBuilder processBuilder = new ProcessBuilder("arp", "-a");
            Process process = processBuilder.start();

            BufferedReader reader = new BufferedReader(new InputStreamReader(process.getInputStream()));
            String line;

            // Read the terminal output line by line
            while ((line = reader.readLine()) != null) {
                // If the terminal output contains the MAC address, they are on the Wi-Fi!
                if (line.toLowerCase().replace("-", ":").contains(normalizedTarget)) {
                    return true;
                }
            }
        } catch (Exception e) {
            System.err.println("Network scan failed: " + e.getMessage());
        }

        return false;
    }
}
