# MITRE ATT&CK Technique Classification

## 1. Project Overview
This independent learning exercise explores the MITRE ATT&CK framework and how cybersecurity events can be mapped to adversary tactics and techniques.

## 2. Objective
To practise classifying security-event descriptions using the MITRE ATT&CK knowledge base and writing concise, evidence-based explanations.

## 3. Reference Framework
- MITRE ATT&CK Enterprise
- Official technique descriptions and identifiers

## 4. Classification Exercises

### Scenario 1: Repeated SSH Authentication Failures
- Tactic: Credential Access
- Technique: Brute Force (T1110)
- Sub-technique: Password Guessing (T1110.001)
- Rationale: Repeated password attempts are consistent with password-guessing behaviour.
- Limitation: Failed attempts do not prove successful access.

### Scenario 2: Deceptive Email Link
- Tactic: Initial Access
- Technique: Phishing (T1566)
- Possible sub-technique: Spearphishing Link (T1566.002)
- Rationale: The scenario describes an email intended to persuade a recipient to follow a deceptive link.
- Limitation: The targeted nature of the campaign must be established before selecting the spearphishing sub-technique.

### Scenario 3: Unusual PowerShell Execution
- Tactic: Execution
- Technique: Command and Scripting Interpreter (T1059)
- Sub-technique: PowerShell (T1059.001)
- Rationale: The event records PowerShell being used to execute commands.
- Limitation: PowerShell is a legitimate administrative tool. Execution alone does not prove malicious activity.

## 5. Investigation Methodology
1. Reviewed the event description.
2. Identified the behaviour represented by the available evidence.
3. Consulted the MITRE ATT&CK Enterprise knowledge base.
4. Selected a relevant tactic and technique.
5. Documented the reasoning and limitations.

## 6. Skills Demonstrated
- Cybersecurity event classification
- MITRE ATT&CK framework fundamentals
- Security investigation
- Evidence-based reasoning
- Technical documentation

## 7. Scope
This is an independent learning exercise using illustrative scenarios. It is not presented as a completed professional threat investigation.
