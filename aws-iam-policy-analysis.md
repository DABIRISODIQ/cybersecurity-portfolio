# AWS IAM Policy Analysis

## 1. Project Overview
This project involved examining AWS Identity and Access Management (IAM) policy configuration as part of a controlled cloud security exercise.

## 2. Objective
To understand how IAM policies control access to cloud resources and identify permissions that require closer security review.

## 3. Tools and Technologies
- Amazon Web Services (AWS)
- IAM policy JSON
- Cloud security fundamentals

## 4. Methodology
1. Examined an IAM policy configuration.
2. Reviewed the Effect, Action and Resource elements.
3. Identified the `iam:AttachUserPolicy` permission in the available evidence.
4. Considered how policy attachment permissions could affect access management.
5. Reviewed the importance of restricting permissions to authorized identities and resources.

## 5. Key Observation
The available policy evidence included the `iam:AttachUserPolicy` action.

This action can attach a managed policy to an IAM user. Its security implications depend on the permitted resources, policy ARN restrictions, conditions and other applicable controls.

## 6. Security Recommendations
- Apply least-privilege access.
- Restrict which managed policies can be attached.
- Limit permissions to intended IAM identities.
- Review permissions regularly.
- Use policy validation and security analysis tools.

## 7. Scope and Safety
This was a cloud security learning exercise. No claim is made that an AWS account was compromised or that an exploitable misconfiguration was confirmed.

## 8. Skills Demonstrated
- AWS IAM fundamentals
- JSON policy interpretation
- Cloud permission analysis
- Access-control risk assessment
- Security documentation
