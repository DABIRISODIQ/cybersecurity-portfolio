# ModSecurity WAF Configuration and Testing

## 1. Project Overview
This project involved configuring and testing ModSecurity, a Web Application Firewall (WAF), in a controlled laboratory environment.

## 2. Objective
To understand how a WAF evaluates HTTP requests, applies security rules and records relevant events in its audit log.

## 3. Tools
- ModSecurity
- Web server and test web application used in the lab
- Browser or HTTP testing tool

## 4. Methodology
1. Reviewed the ModSecurity configuration.
2. Created or examined a custom security rule.
3. Sent test requests to the application in the controlled lab.
4. Observed the HTTP response.
5. Reviewed the corresponding audit-log entry.

## 5. Observations
The available evidence includes a custom ModSecurity rule, an HTTP 403 response and an audit-log entry.

The exact rule ID, matched condition and reason for blocking will be documented after reviewing the original evidence.

## 6. Security Lessons
- WAF rules can help protect web applications by inspecting HTTP requests.
- HTTP response codes provide useful investigation clues but must be interpreted with supporting evidence.
- Audit logs help analysts investigate security events.
- Rules should be tested carefully to reduce false positives and avoid blocking legitimate traffic.

## 7. Scope and Safety
Testing was performed in a controlled lab environment. This case study does not claim that a production system was compromised or that every attack was prevented.

## 8. Skills Demonstrated
- Basic WAF configuration and testing
- HTTP response interpretation
- Security log review
- Technical documentation and evidence-based analysis
