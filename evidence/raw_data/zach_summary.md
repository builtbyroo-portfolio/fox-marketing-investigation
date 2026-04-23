# OSINT Investigation Summary

| Field | Value |
|-------|-------|
| Investigation | zach |
| Case # | 1234 |
| Investigator | raze |
| Date | 2026-04-20 19:41 |
| Target type | domain/ip |
| Pivot depth | 2 |

## Seed Data

| Category | Count | Values |
|----------|-------|--------|
| Emails | 0 | — |
| Phones | 0 | — |
| Usernames | 0 | — |
| Full names | 0 | — |
| Domains | 0 | — |
| IPs | 1 | 107.200.147.244 |
| Addresses | 0 | — |
| MACs | 0 | — |
| SSIDs | 0 | — |

## Discovery

| Source | Result |
|--------|--------|
| Subdomains (all depths) | 0
0 |
| holehe service registrations | see email_osint/ + pivot/ |
| sherlock social profiles | see username_osint/ + pivot/ |
| nmap (depth 0 only) | see domain_osint/ + ip_osint/ |

### Pivot Depth 1
```
# Entities discovered at pivot depth 1
# Mon Apr 20 07:43:07 PM EDT 2026
email: abuse@att.net
email: ipadmin@att.com
email: rm-ipspecialist@att.com
email: routing_poc@att.com
username: abuse
username: ipadmin
username: rm-ipspecialist
username: rmipspecialist
username: rm.ipspecialist
username: rm_ipspecialist
username: routing_poc
username: routingpoc
username: routing.poc
```

### Pivot Depth 2
```
# Entities discovered at pivot depth 2
# Mon Apr 20 07:48:02 PM EDT 2026
email: domainabuse@cscglobal.com
username: domainabuse
ip: 144.160.155.43
ip: 144.160.36.42
```

## File Tree
```
burp/import_guide.txt
burp/scope.json
burp/target_list.txt
ip_osint/asn/107_200_147_244_ipinfo.json
ip_osint/nmap/107_200_147_244_nmap.txt
ip_osint/reverse_dns/107_200_147_244_rdns.txt
ip_osint/whois/107_200_147_244.txt
maltego/entities.csv
maltego/import_guide.txt
pivot/depth_1/discovered_entities.txt
pivot/depth_1/email_osint/dns_abuse_att_net.txt
pivot/depth_1/email_osint/dns_ipadmin_att_com.txt
pivot/depth_1/email_osint/dns_rm-ipspecialist_att_com.txt
pivot/depth_1/email_osint/dns_routing_poc_att_com.txt
pivot/depth_1/email_osint/harvester_abuse_att_net.txt
pivot/depth_1/email_osint/harvester_ipadmin_att_com.txt
pivot/depth_1/email_osint/harvester_rm-ipspecialist_att_com.txt
pivot/depth_1/email_osint/harvester_routing_poc_att_com.txt
pivot/depth_1/email_osint/holehe_abuse_att_net.txt
pivot/depth_1/email_osint/holehe_ipadmin_att_com.txt
pivot/depth_1/email_osint/holehe_rm-ipspecialist_att_com.txt
pivot/depth_1/email_osint/holehe_routing_poc_att_com.txt
pivot/depth_1/email_osint/whois_abuse_att_net.txt
pivot/depth_1/email_osint/whois_ipadmin_att_com.txt
pivot/depth_1/email_osint/whois_rm-ipspecialist_att_com.txt
pivot/depth_1/email_osint/whois_routing_poc_att_com.txt
pivot/depth_2/discovered_entities.txt
pivot/depth_2/email_osint/dns_domainabuse_cscglobal_com.txt
pivot/depth_2/email_osint/harvester_domainabuse_cscglobal_com.txt
pivot/depth_2/email_osint/holehe_domainabuse_cscglobal_com.txt
pivot/depth_2/email_osint/whois_domainabuse_cscglobal_com.txt
pivot/depth_2/ip_osint/asn/144_160_155_43_ipinfo.json
pivot/depth_2/ip_osint/asn/144_160_36_42_ipinfo.json
pivot/depth_2/ip_osint/reverse_dns/144_160_155_43_rdns.txt
pivot/depth_2/ip_osint/reverse_dns/144_160_36_42_rdns.txt
pivot/depth_2/ip_osint/whois/144_160_155_43.txt
pivot/depth_2/ip_osint/whois/144_160_36_42.txt
recon_ng/workspace.rc
seed/ip_addresses.txt
spiderfoot/targets.txt
summary.md
timeline.log
```
