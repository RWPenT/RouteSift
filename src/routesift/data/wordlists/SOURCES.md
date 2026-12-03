# Wordlist Sources and Attribution

Last updated: 2026-12-03.

The separate original-source archive has been removed. The links below identify the upstream sources for the imported or filtered wordlists in this project.

For merged path lists, blank lines and exact duplicate lines were removed. Duplicate checks were case-sensitive and kept the first occurrence.

## directories.txt

Current size: **1,072,332 lines** (29,275,860 bytes). API routes and JSON paths are stored separately under file_paths/.

### Initial combined list

SecLists and Assetnote were first combined into 831,951 unique entries. The two manual additions below brought that initial total to 831,953.

| Source | Source entries | License |
| --- | ---: | --- |
| [SecLists combined_directories.txt](https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/combined_directories.txt) | 128,628 | MIT; licenses/SecLists-MIT-LICENSE.txt |
| [Assetnote directories, 2026-02-27](https://wordlists-cdn.assetnote.io/data/automated/httparchive_directories_1m_2026_02_27.txt) | 703,323 | Apache-2.0; licenses/Assetnote-Apache-2.0-LICENSE.txt |

Manual additions: user.txt and users.txt, added by Ramil Eminov on 2026-12-03.

### Additional path imports

| Source | Candidate entries checked | New unique entries |
| --- | ---: | ---: |
| [OWASP-Hunting discovery wordlist](https://github.com/OWASP/OWASP-Hunting/blob/main/Discovery-Wordlists/discovery-wordlists.txt) | 207 path entries | 67 |
| [Trickest robots top-1000](https://github.com/trickest/wordlists/blob/main/robots/top-1000.txt) | 2,335 path entries | 1,982 |
| [FuzzDB predictable file paths](https://github.com/fuzzdb-project/fuzzdb/tree/master/discovery/predictable-filepaths) | 86 candidate text files | 138,016 |
| [Dirsearch bundled lists](https://github.com/maurosoria/dirsearch/tree/master/db) | 35 candidate text files (dicc.txt and literal-path category lists) | 6,071 |
| [Assetnote directories, 2026-08-27](https://wordlists-cdn.assetnote.io/data/automated/httparchive_directories_1m_2026_08_27.txt) | 696,827 source lines | 133,038 |
| [Assetnote API routes, 2026-08-27](https://wordlists-cdn.assetnote.io/data/automated/httparchive_apiroutes_2026_08_27.txt) | 402,979 path-like entries | 399,437 |
| [Assetnote API routes, 2026-02-27](https://wordlists-cdn.assetnote.io/data/automated/httparchive_apiroutes_2026_02_27.txt) | 363,946 path-like entries | 158,424 |

Across these later imports, **837,035 unique entries** were added. Comments, non-path data, query strings, malformed entries, and exact duplicates were excluded as appropriate. The February 2026 API list had 364,056 source lines; 205,522 path-like lines were already present or duplicates.

## file_paths/

### Derived API routes

api_routes.txt contains 588,515 unique paths selected from ../directories.txt. The extraction matches explicit API-related path components (api, apis, rest, graphql, graphiql, gql, swagger, openapi, rpc, jsonrpc, jsonapi, wp-json) and versioned routes such as /v1/users (the version must be followed by another path component). Since the merged source list does not retain per-line source labels, this is a marker-based extraction and may omit API paths without these markers. API-marked non-JSON entries were moved out of directories.txt and are preserved here; JSON-suffix entries are stored in json_paths.txt.

### JSON paths

json_paths.txt contains **8,778 unique concrete paths whose final component has the .json extension**; 15 entries have a trailing slash. Existing JSON file paths were moved out of directories.txt and api_routes.txt to avoid duplicate scans. The two variable templates `%EXT%.json` and `%SUBJECT%.json` remain in directories.txt; the path builder skips them.

| Source | Matching .json entries | New unique entries |
| --- | ---: | ---: |
| Existing directories.txt | 161 | 161 |
| Existing api_routes.txt | 7,980 | 7,980 |
| [SecLists Swagger](https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/Service-Specific/Swagger.txt) | 636 | 626 |
| [SecLists API endpoints](https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/api/api-endpoints.txt) | 21 | 11 |
| [SecLists raft-large-files](https://github.com/danielmiessler/SecLists/blob/master/Discovery/Web-Content/raft-large-files.txt) | 1 | 0 |

The SecLists entries use the MIT license; see licenses/SecLists-MIT-LICENSE.txt. JSON.Fuzzing payloads were excluded because they are request-body data, not path candidates.

### Extension-specific wordlists

The multi-extension Assetnote wordlists have been split by final filename extension. Each line was assigned to exactly one output file, preserving all entries. The 18 extension-specific files contain **4,929,321 unique entries** in total.

They come from the [Assetnote 2026-08-27 catalog](https://wordlists.assetnote.io/) and these grouped source files: [ASP family](https://wordlists-cdn.assetnote.io/data/automated/httparchive_aspx_asp_cfm_svc_ashx_asmx_2026_08_27.txt), [CGI and PL](https://wordlists-cdn.assetnote.io/data/automated/httparchive_cgi_pl_2026_08_27.txt), [HTML and HTM](https://wordlists-cdn.assetnote.io/data/automated/httparchive_html_htm_2026_08_27.txt), and [JSP, JSPA, DO and ACTION](https://wordlists-cdn.assetnote.io/data/automated/httparchive_jsp_jspa_do_action_2026_08_27.txt).

| Local file | Lines |
| --- | ---: |
| assetnote_action_2026_08_27.txt | 1,087 |
| assetnote_ashx_2026_08_27.txt | 8,100 |
| assetnote_asmx_2026_08_27.txt | 63 |
| assetnote_asp_2026_08_27.txt | 15,717 |
| assetnote_aspx_2026_08_27.txt | 42,069 |
| assetnote_cfm_2026_08_27.txt | 3,015 |
| assetnote_cgi_2026_08_27.txt | 1,956 |
| assetnote_do_2026_08_27.txt | 10,825 |
| assetnote_htm_2026_08_27.txt | 57,732 |
| assetnote_html_2026_08_27.txt | 608,482 |
| assetnote_js_2026_08_27.txt | 3,981,908 |
| assetnote_jsp_2026_08_27.txt | 7,369 |
| assetnote_jspa_2026_08_27.txt | 19 |
| assetnote_php_2026_08_27.txt | 164,319 |
| assetnote_pl_2026_08_27.txt | 2,240 |
| assetnote_svc_2026_08_27.txt | 31 |
| assetnote_txt_2026_08_27.txt | 14,549 |
| assetnote_xml_2026_08_27.txt | 9,840 |

The file httparchive_parameters_top_1m_2026_02_27.txt is a separate Assetnote query-parameter-name list, not a path list. It contains 375,798 source lines: [download](https://wordlists-cdn.assetnote.io/data/automated/httparchive_parameters_top_1m_2026_02_27.txt).

## subdomains.txt

Current size: **3,319,970 candidate labels**.

### SecLists

Source: [subdomains-top1million-110000.txt](https://github.com/danielmiessler/SecLists/blob/master/Discovery/DNS/subdomains-top1million-110000.txt).

- Downloaded: 2026-12-03; 110,000 entries.
- SHA-256: 7b8359732bdee838ecdb9ef2cd3bb9a792347dab0457fd9b33a9b152d8dc238d.
- License: MIT; see licenses/SecLists-MIT-LICENSE.txt.

### Assetnote HTTPArchive, 2026-02-27

Source: [httparchive_subdomains_2026_02_27.txt](https://wordlists-cdn.assetnote.io/data/automated/httparchive_subdomains_2026_02_27.txt).

- Source lines checked: 3,244,387.
- Valid DNS-style candidate names: 3,242,339.
- New unique names appended: 3,209,970.
- Existing or duplicate names skipped: 32,369.
- Blank, comment, or invalid-format lines skipped: 2,048.
- Source SHA-256: 485c1bb7281c43ce31ac67fa0031d564a87da6267540795fe842f67e4f9b5058.
- The list is generated with Commonspeak2 from public HTTPArchive and Hacker News data; see the [Assetnote workflow](https://github.com/assetnote/wordlists/blob/master/.github/workflows/wordlists.yml) and [Commonspeak2 description](https://github.com/assetnote/commonspeak2).
- License: Apache-2.0; see licenses/Assetnote-Apache-2.0-LICENSE.txt.

## License notes

| Source | Upstream license | Local notice |
| --- | --- | --- |
| SecLists | MIT | licenses/SecLists-MIT-LICENSE.txt |
| Assetnote | Apache-2.0 | licenses/Assetnote-Apache-2.0-LICENSE.txt |
| OWASP-Hunting | MIT | licenses/OWASP-Hunting-MIT-LICENSE.txt |
| Trickest wordlists | MIT | licenses/Trickest-MIT-LICENSE.txt |
| FuzzDB | New BSD and Creative Commons Attribution, depending on content | licenses/FuzzDB-Copyright.txt |
| Dirsearch | GNU GPL version 2, as stated in its README | licenses/Dirsearch-GPL-2.0.txt |

Keep source attribution and license notices with the wordlists when redistributing them.
