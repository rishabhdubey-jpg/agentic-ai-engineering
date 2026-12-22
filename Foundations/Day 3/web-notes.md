# Run these in PowerShell or WSL to see DNS, TCP, TLS, headers, and status codes live:
### Bash See DNS lookup, TCP connect, TLS handshake, request/response headers
```curl -v https://api.github.com/users/octocat```

### See a 301/302 redirect and Location header
```curl -I http://github.com```

### Inspect cookies being set
```curl -v -c cookies.txt https://httpbin.org/cookies/set/session_id/12345```



```
Windows PowerShell 5.1
Copyright (C) Microsoft Corporation. All rights reserved.

PS C:\Users\Rishabh Dubey> curl.exe -v https://api.github.com/users/octocat
* Host api.github.com:443 was resolved.
* IPv6: (none)
* IPv4: 20.207.73.85
*   Trying 20.207.73.85:443...
* schannel: disabled automatic use of client certificate
* ALPN: curl offers http/1.1
* ALPN: server accepted http/1.1
* Established connection to api.github.com (20.207.73.85 port 443) from 192.167.2.251 port 60403
* using HTTP/1.x
> GET /users/octocat HTTP/1.1
> Host: api.github.com
> User-Agent: curl/8.23.0
> Accept: */*
>
* Request completely sent off
* schannel: remote party requests renegotiation
* schannel: renegotiating SSL/TLS connection
* schannel: SSL/TLS connection renegotiated
* schannel: remote party requests renegotiation
* schannel: renegotiating SSL/TLS connection
* schannel: SSL/TLS connection renegotiated
< HTTP/1.1 200 OK
< Date: Mon, 21 Dec 2026 04:32:55 GMT
< Content-Type: application/json; charset=utf-8
< Cache-Control: public, max-age=60, s-maxage=60
< Vary: Accept,Accept-Encoding, Accept, X-Requested-With
< ETag: W/"5a2e1e8895930a1004373775ad5a60b5b32d6a4698411a31af2bab1c1f43afcf"
< Last-Modified: Sun, 22 Nov 2026 12:47:20 GMT
< X-GitHub-Media-Type: github.v3; format=json
< x-github-api-version-selected: 2022-11-28
< Access-Control-Expose-Headers: ETag, Link, Location, Retry-After, X-GitHub-OTP, X-RateLimit-Limit, X-RateLimit-Remaining, X-RateLimit-Used, X-RateLimit-Resource, X-RateLimit-Reset, X-OAuth-Scopes, X-Accepted-OAuth-Scopes, X-Poll-Interval, X-GitHub-Media-Type, X-GitHub-SSO, X-GitHub-Request-Id, Deprecation, Sunset, Warning
< Access-Control-Allow-Origin: *
< Strict-Transport-Security: max-age=31536000; includeSubdomains; preload
< X-Frame-Options: deny
< X-Content-Type-Options: nosniff
< X-XSS-Protection: 0
< Referrer-Policy: origin-when-cross-origin, strict-origin-when-cross-origin
< Content-Security-Policy: default-src 'none'
< Server: github.com
< Accept-Ranges: bytes
< X-RateLimit-Limit: 60
< X-RateLimit-Remaining: 58
< X-RateLimit-Used: 2
< X-RateLimit-Resource: core
< X-RateLimit-Reset: 1797831033
< Content-Length: 1350
< X-GitHub-Request-Id: 0E73:9BB2D:4688377:7222E1F:6B28AC92
< x-github-edge-region: centralindia
<
{
  "login": "octocat",
  "id": 583231,
  "node_id": "MDQ6VXNlcjU4MzIzMQ==",
  "avatar_url": "https://avatars.githubusercontent.com/u/583231?v=4",
  "gravatar_id": "",
  "url": "https://api.github.com/users/octocat",
  "html_url": "https://github.com/octocat",
  "followers_url": "https://api.github.com/users/octocat/followers",
  "following_url": "https://api.github.com/users/octocat/following{/other_user}",
  "gists_url": "https://api.github.com/users/octocat/gists{/gist_id}",
  "starred_url": "https://api.github.com/users/octocat/starred{/owner}{/repo}",
  "subscriptions_url": "https://api.github.com/users/octocat/subscriptions",
  "organizations_url": "https://api.github.com/users/octocat/orgs",
  "repos_url": "https://api.github.com/users/octocat/repos",
  "events_url": "https://api.github.com/users/octocat/events{/privacy}",
  "received_events_url": "https://api.github.com/users/octocat/received_events",
  "type": "User",
  "user_view_type": "public",
  "site_admin": false,
  "name": "The Octocat",
  "company": "@github",
  "blog": "https://github.blog",
  "location": "San Francisco",
  "email": null,
  "hireable": null,
  "bio": null,
  "twitter_username": null,
  "public_repos": 8,
  "public_gists": 8,
  "followers": 25735,
  "following": 9,
  "created_at": "2011-01-25T18:44:36Z",
  "updated_at": "2026-11-22T12:47:20Z"
}
* Connection #0 to host api.github.com:443 left intact
PS C:\Users\Rishabh Dubey> curl.exe -I http://github.com
HTTP/1.1 301 Moved Permanently
Content-Length: 0
Location: https://github.com/

PS C:\Users\Rishabh Dubey> curl.exe -v -c cookies.txt https://httpbin.org/cookies/set/session_id/12345
* Host httpbin.org:443 was resolved.
* IPv6: (none)
* IPv4: 54.172.45.38, 44.209.237.184, 3.221.253.123
*   Trying 54.172.45.38:443...
*   Trying 44.209.237.184:443...
* schannel: disabled automatic use of client certificate
* ALPN: curl offers http/1.1
* ALPN: server accepted http/1.1
* Established connection to httpbin.org (54.172.45.38 port 443) from 192.167.2.251 port 61706
* using HTTP/1.x
> GET /cookies/set/session_id/12345 HTTP/1.1
> Host: httpbin.org
> User-Agent: curl/8.23.0
> Accept: */*
>
* Request completely sent off
* schannel: remote party requests renegotiation
* schannel: renegotiating SSL/TLS connection
* schannel: SSL/TLS connection renegotiated
< HTTP/1.1 302 Found
< access-control-allow-credentials: true
< access-control-allow-origin: *
< access-control-expose-headers: Retry-After, RateLimit, RateLimit-Policy, WWW-Authenticate
< content-length: 223
< content-type: text/html; charset=utf-8
< location: /cookies
* Added cookie session_id="12345" for domain httpbin.org, path /, expire 0
< set-cookie: session_id=12345; Secure; Path=/
< x-content-type-options: nosniff
< date: Mon, 21 Dec 2026 04:36:45 GMT
<
<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 3.2 Final//EN">
<title>Redirecting...</title>
<h1>Redirecting...</h1>
<p>You should be redirected automatically to target URL: <a href="/cookies">/cookies</a>.  If not click the link.* Connection #0 to host httpbin.org:443 left intact
PS C:\Users\Rishabh Dubey>
```


# Inspect in Chrome DevTools:

* Open DevTools (F12) → Network tab → visit any site (e.g., github.com).

* Click the first document request and inspect Headers (Status Code, Request/Response Headers, Content-Type, Cache-Control), Cookies, and the Timing tab (DNS Lookup, Initial Connection, SSL/TLS, Waiting/TTFB).

### Header:
```
Request URL
https://github.com/
Request method
GET
Status code
200 OK
Remote address
20.207.73.82:443
Referrer policy
strict-origin-when-cross-origin
cache-control
max-age=0, private, must-revalidate
content-encoding
gzip
content-security-policy
default-src 'none'; base-uri 'self'; child-src github.githubassets.com github.com/assets-cdn/worker/ github.com/assets/ gist.github.com/assets-cdn/worker/; connect-src 'self' uploads.github.com www.githubstatus.com collector.github.com raw.githubusercontent.com api.github.com github-cloud.s3.amazonaws.com github-production-repository-file-5c1aeb.s3.amazonaws.com github-production-upload-manifest-file-7fdce7.s3.amazonaws.com github-production-user-asset-6210df.s3.amazonaws.com *.rel.tunnels.api.visualstudio.com wss://*.rel.tunnels.api.visualstudio.com github.githubassets.com objects-origin.githubusercontent.com copilot-proxy.githubusercontent.com proxy.individual.githubcopilot.com proxy.business.githubcopilot.com proxy.enterprise.githubcopilot.com *.actions.githubusercontent.com wss://*.actions.githubusercontent.com productionresultssa0.blob.core.windows.net productionresultssa1.blob.core.windows.net productionresultssa2.blob.core.windows.net productionresultssa3.blob.core.windows.net productionresultssa4.blob.core.windows.net productionresultssa5.blob.core.windows.net productionresultssa6.blob.core.windows.net productionresultssa7.blob.core.windows.net productionresultssa8.blob.core.windows.net productionresultssa9.blob.core.windows.net productionresultssa10.blob.core.windows.net productionresultssa11.blob.core.windows.net productionresultssa12.blob.core.windows.net productionresultssa13.blob.core.windows.net productionresultssa14.blob.core.windows.net productionresultssa15.blob.core.windows.net productionresultssa16.blob.core.windows.net productionresultssa17.blob.core.windows.net productionresultssa18.blob.core.windows.net productionresultssa19.blob.core.windows.net productionresultssa30.blob.core.windows.net productionresultssa31.blob.core.windows.net productionresultssa32.blob.core.windows.net github-production-repository-image-32fea6.s3.amazonaws.com github-production-release-asset-2e65be.s3.amazonaws.com insights.github.com wss://alive.github.com wss://alive-staging.github.com api.githubcopilot.com api.individual.githubcopilot.com api.business.githubcopilot.com api.enterprise.githubcopilot.com wss://*.wps.githubcopilot.com wss://production-copilot-host.webpubsub.azure.com wss://production-copilot-host-centralus.webpubsub.azure.com wss://production-copilot-host-centralus-02.webpubsub.azure.com wss://production-copilot-host-westus.webpubsub.azure.com wss://production-copilot-host-westus3.webpubsub.azure.com wss://production-copilot-host-eastasia.webpubsub.azure.com wss://production-copilot-host-austriaeast.webpubsub.azure.com api.github.com/cmc_internal/api/; font-src github.githubassets.com; form-action 'self' github.com gist.github.com copilot-workspace.githubnext.com objects-origin.githubusercontent.com; frame-ancestors 'none'; frame-src viewscreen.githubusercontent.com notebooks.githubusercontent.com; img-src 'self' data: blob: github.githubassets.com media.githubusercontent.com camo.githubusercontent.com identicons.github.com avatars.githubusercontent.com private-avatars.githubusercontent.com github-cloud.s3.amazonaws.com objects.githubusercontent.com release-assets.githubusercontent.com secured-user-images.githubusercontent.com user-images.githubusercontent.com private-user-images.githubusercontent.com opengraph.githubassets.com repository-images.githubusercontent.com marketplace-screenshots.githubusercontent.com copilotprodattachments.blob.core.windows.net/github-production-copilot-attachments/ github-production-user-asset-6210df.s3.amazonaws.com customer-stories-feed.github.com spotlights-feed.github.com explore-feed.github.com *.googleusercontent.com objects-origin.githubusercontent.com *.githubusercontent.com images.ctfassets.net/8aevphvgewt8/; manifest-src 'self'; media-src github.com user-images.githubusercontent.com secured-user-images.githubusercontent.com private-user-images.githubusercontent.com github-production-user-asset-6210df.s3.amazonaws.com gist.github.com github.githubassets.com assets.ctfassets.net/8aevphvgewt8/ videos.ctfassets.net/8aevphvgewt8/; script-src github.githubassets.com 'sha256-j5P+5/dgEXruf2TAptZ9PfZnp+oyJn16ilOjeTBeeig='; style-src 'unsafe-inline' github.githubassets.com; upgrade-insecure-requests; worker-src github.githubassets.com github.com/assets-cdn/worker/ github.com/assets/ gist.github.com/assets-cdn/worker/
content-type
text/html; charset=utf-8
date
Mon, 21 Dec 2026 04:38:13 GMT
etag
W/"545a915d575ebcc9ea6680bab467c4be"
referrer-policy
origin-when-cross-origin, strict-origin-when-cross-origin
server
github.com
set-cookie
ui_eligible=code_view.repos; domain=github.com; path=/; expires=Tue, 21 Dec 2027 04:38:12 GMT; secure; HttpOnly; SameSite=Lax
set-cookie
_gh_sess=8MgOFGrWIY%2BKXMCXGozLSyPECKsi35OIQYEXBKdd0A%2BnIlB1w1e%2BI81vfcqxYNvoysn5xdLCnqzaB%2Bm0L88rhBoz6GrGaKR5pOBxo9y3dNwyjVhEe3We6xZrT9bcNVqU28Cf86uE6rJx8UQMYbkNh61fJDqn6BCs21xFl6CkcncP6SSErxsz3hOcCvugqcTvZaLm0%2FrYn6ifYmvt3XtVGZH01LJAyS3M0Me5ibyfTe0CQ%2FrJzimoVMXKxih3%2Fzg7gwjug6U3riBa2l48K4QKyigQ28yHUW5sKXlpgzCiU6d1UTKHEE6cLXm1zdvLO7%2FqWMGijp0qHJpvfe9wTLiMvBXSV0z22FmUCn1cxTHdzXWFcejMDNeV4jiHoWqk%2F1i2--w5bpglqLtIrkZN58--Q7XSz9qyzGjruJU1YXGKpA%3D%3D; path=/; secure; httponly; SameSite=Lax
strict-transport-security
max-age=31536000; includeSubdomains; preload
vary
X-Fetch-Nonce, X-PJAX, X-PJAX-Container, Turbo-Visit, Turbo-Frame, X-Requested-With, X-GitHub-Client-Version, Accept, Sec-Fetch-Site,Accept-Encoding, Accept, X-Requested-With
x-content-type-options
nosniff
x-fetch-nonce
v2:34bc8504-df28-6fd8-bcf9-55af90c2b692
x-frame-options
deny
x-github-edge-region
centralindia
x-github-request-id
10E9:0C74:2E271F0:4A514C2:6B28AD20
x-xss-protection
0
:authority
github.com
:method
GET
:path
/
:scheme
https
accept
text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8
accept-encoding
gzip, deflate, br, zstd
accept-language
en-US,en;q=0.8
cache-control
max-age=0
cookie
ext_name=ojplmecpdpgccookcobabopnaifgidhf; _device_id=fa3384c1860c8b3325cd792ba7ce4d40; user_session=mWZiz8oVQIRw-_YeiJiwFgDs-eq7OlyvpNcilgcD2NTbZok_; __Host-user_session_same_site=mWZiz8oVQIRw-_YeiJiwFgDs-eq7OlyvpNcilgcD2NTbZok_; logged_in=yes; dotcom_user=rishabhdubey-jpg; dashboard_surface_inbox_options_tip_dismissed=1; _octo=GH1.1.1453386341.1797353288; ui_eligible=code_view.repos; color_mode=%7B%22color_mode%22%3A%22auto%22%2C%22light_theme%22%3A%7B%22name%22%3A%22light%22%2C%22color_mode%22%3A%22light%22%7D%2C%22dark_theme%22%3A%7B%22name%22%3A%22dark_tritanopia%22%2C%22color_mode%22%3A%22dark%22%7D%7D; GHCC=Required:1-Analytics:0-SocialMedia:0-Advertising:0; cpu_bucket=lg; preferred_color_mode=dark; tz=Asia%2FCalcutta; last_write_ms=1797827872524; __Host-ghlw=kQTuD09B1ON4FdZPL5WkDqm2QPUAsajD9zy%2F9LkgXMnNUktZtOR9VPhqzPJgRb7K24Nm3BYWd85swt0%2FiG0mXn10gazL7UD%2F6eHIhfXzi7qGUvOlFlxO2U%2BksmVsxnj5W1NxWZL8b9Hz26Ri8dIvGB2CS%2B27y1b11oF4vwqchur2BAjRVgha4AZEPGN4YwVWXBoR3VwUBhAn1qqwbTg9WRcypaRfaBf5GhvP%2BeNnKn3s5UiPJ1Z8HCrk9Gim4gxd69czlEXCoQpz7Hl5PPwCxZwGmQ3vlYOnG67a--wW8OqtwbkfiFvoYQ--MH%2BMa1iqpttcGL%2FStLlTuw%3D%3D; _gh_sess=CFMzDnnLXWSad1ab1sYGEhjQU51Dk2gqnlo8TXQQaoRx6uw9jMWuSlTu6CRHlDxt5E%2FnhmGEM7dxKpdYBFEmOMKklffvjUcKXdMJ3lv72FRHW4TRcKN3nfXsvKSgm00keIZy9XxYYKWi8GdFYBqFAb%2BXluaI8ddJk93%2FSW%2F6MdpXhmLjiH8VHVTD9PFFDH7RDTUxHOYvoaJqCnyEcKliWVZiIJtcDK4hz%2F9DycjFjxCmECMm5nX6hd48ZwaSZKX4FL0xMTRljrR8hnnCDdwWkJNFllHkHFgD87Q6mqRrpNng8zRfgGFjBHbaF6v8KzDDhL0ED5jR%2B%2B3WY9xejd5OZ%2Bm86AXhgHPCpee3bddxfHGrDt6EkvWHCNRqxhraq0nO--3rQ%2Bwz82xRokWloH--3vqIpezC9482vpgUUIzSkQ%3D%3D; _dd_s_v2=id=76cc42a0-3583-46e4-a4db-c21184706622&created=1797827872859&expire=1797828792805&c=0
if-none-match
W/"51dd15f9cff653fcd1e7a7987567969b"
priority
u=0, i
sec-ch-ua
"Brave";v="159", "Not/A)Brand";v="8", "Chromium";v="159"
sec-ch-ua-mobile
?1
sec-ch-ua-platform
"Android"
sec-fetch-dest
document
sec-fetch-mode
navigate
sec-fetch-site
same-origin
sec-fetch-user
?1
sec-gpc
1
upgrade-insecure-requests
1
user-agent
Mozilla/5.0 (Linux; Android 16; Pixel 10) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Mobile Safari/537.36
```

### Timing:

```
Queued at 0 us

Started at 6.46 ms

Resource scheduling

Queueing                                    DURATION 6.46 ms

Connection start

Stalled                                     DURATION 17.00 ms

Request/Response                            DURATION 

Request sent                                0.58 ms

Waiting for server
response                                    1.20 s

Content download                            167.63 ms

```