# OpsForge Vision Expansion Proposal

## Purpose

This document outlines a strategy for expanding OpsForge into a unified IT
Operations Platform while keeping the product focused. The goal is to integrate
infrastructure services rather than replace them.

## Core Principle

OpsForge should be the central pane of glass for IT operations. It should
collect, correlate, and present operational data from existing systems rather
than becoming a VPN server, domain controller, or file server.

## Core Platform

- Asset management
- Repair tracking
- Preventive maintenance
- Documentation and runbooks
- Dashboards and analytics
- User and team management
- Audit logging

## Infrastructure Module

- Windows Server health
- File server capacity and permissions overview
- DNS and DHCP monitoring
- VPN status for WireGuard, OpenVPN, and similar services
- Certificate expiration tracking
- Backup success and failure monitoring
- Service health monitoring

## Automation Module

- PowerShell script library
- Scheduled maintenance jobs
- Device provisioning workflows
- Self-healing automations
- Remote execution

## Monitoring Module

- Server CPU, RAM, and disk metrics
- Storage capacity alerts
- Network availability
- Service uptime
- Application health
- Alert history

## AI Operations Assistant

- Incident analysis
- Root cause suggestions
- Runbook search
- PowerShell command recommendations
- Historical issue correlation
- Knowledge base search

## Integration Philosophy

OpsForge should integrate with Active Directory, Microsoft 365, ServiceNow,
GitHub, Windows Server, virtualization platforms, monitoring tools, cloud
providers, and networking equipment through APIs or agents. It should not
attempt to replace those products.

## Long-Term Vision

Position OpsForge as an enterprise operations platform capable of unifying
assets, documentation, monitoring, automation, and AI-assisted troubleshooting
into a single interface. New capabilities should be implemented as optional
modules so organizations can adopt only what they need.

## Suggested Roadmap

1. Complete the current asset, repair, and preventive maintenance modules.
2. Build infrastructure monitoring.
3. Add automation and remote execution.
4. Introduce AI-assisted troubleshooting.
5. Develop enterprise integrations.
6. Create executive dashboards and reporting.
