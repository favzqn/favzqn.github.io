---
title: 'Handling Amazon S3 CORS Errors: A Simple Guide'
pubDate: '2024-03-03'
description: 'How to diagnose and fix Amazon S3 CORS errors. Includes a working CORS configuration with AllowedOrigins, AllowedMethods, and AllowedHeaders explained.'
tags: ['aws', 's3', 'cors', 'web']
category: 'engineering'
---

![S3 CORS Error](https://miro.medium.com/v2/resize:fit:1400/format:webp/1*bWfUIwXAwTPSMRwCYCE1vg.png)

Did you encounter a CORS error while trying to download files from your Amazon S3 bucket? Don't worry, I've got your back. Here's how to understand and fix S3 CORS errors step by step:

### Understanding CORS:

Cross-Origin Resource Sharing (CORS) is a browser security feature that prevents scripts from one domain from accessing resources on another domain. <mark>It's a vital security measure</mark>, btw.

### The Problem:

You'll run into CORS errors when <mark>your S3 bucket's CORS configuration isn't set up properly</mark>. These errors pop up when you're trying to access resources from a different origin or domain (see the above screenshot).

### Fixing CORS Errors in Amazon S3:

Here’s how to solve those CORS errors step by step:

- Head to the AWS Management Console: Log in to your AWS Management Console and find your way to the S3 dashboard.

- Pick Your Bucket: Select the S3 bucket that's giving you trouble with CORS.

- Adjust the CORS Settings: In your bucket's properties or permissions section, go to the CORS configuration settings.

![Pengaturan CORS pada properti bucket S3](https://miro.medium.com/v2/format:webp/1*z_j72UlBBtzlfRSjVKrRxw.png)

- Add CORS Rules: <mark>Add rules that specify which domains can access your bucket's resources</mark>, along with the allowed HTTP methods and headers. Here’s a sample CORS setup:

```json
[
    {
        "AllowedHeaders": ["*"],
        "AllowedMethods": ["PUT", "POST", "DELETE"],
        "AllowedOrigins": ["http://www.your-domain-1.com"],
        "ExposeHeaders": []
    },
    {
        "AllowedHeaders": ["*"],
        "AllowedMethods": ["PUT", "POST", "DELETE"],
        "AllowedOrigins": ["http://www.your-domain-2.com"],
        "ExposeHeaders": []
    },
    {
        "AllowedHeaders": [],
        "AllowedMethods": ["GET"],
        "AllowedOrigins": ["*"],
        "ExposeHeaders": []
    }
]
```

*   **AllowedOrigins**: <mark>Specify the domains allowed to make requests</mark>.
*   **AllowedMethods**: <mark>Define the permitted HTTP methods</mark>.
*   **AllowedHeaders**: <mark>Specify the allowed headers</mark>.

- Save Your Changes: Once you've added your CORS rules, save and you're good to go!

### Verify the fix

1.  Hard-refresh the browser (or disable cache in DevTools) so it doesn't reuse the failed preflight.
2.  Re-run the request. The error should be gone.
3.  Or test from the terminal before touching the app:

```bash
curl -i -X OPTIONS \
  -H "Origin: https://www.your-domain-1.com" \
  -H "Access-Control-Request-Method: PUT" \
  https://your-bucket.s3.amazonaws.com/your-object
```

A `200`/`204` response with `Access-Control-Allow-Origin` headers means the rule matches.

## Why does the error come back? Common gotchas

*   <mark>Origin mismatch</mark> — `https://example.com` and `https://www.example.com` are different origins; so are `http://` vs `https://` and any non-default port. Copy the `Origin` header from the browser console error *exactly*.
*   <mark>Missing AllowedHeaders</mark> — custom headers (e.g. `x-amz-meta-*`, `Authorization`, `Content-Type`) must be allowed explicitly or via `["*"]`.
*   <mark>Missing AllowedMethods</mark> — a `POST` upload fails if the rule only allows `GET`.
*   <mark>No rule at all</mark> — S3 has no CORS configuration by default; every bucket needs one.
*   <mark>Cached failure</mark> — the browser caches preflight results; a fixed rule won't apply until the preflight expires or the tab is reloaded with cache disabled.

## CORS + CloudFront: two different layers

If the bucket sits behind CloudFront, the browser talks to the *distribution*, not to S3. CORS must work at the CloudFront layer too:

*   <mark>Origin request policy</mark> — forward the `Origin` and `Access-Control-Request-*` headers to S3 so S3's CORS rules can evaluate them.
*   <mark>Response headers policy</mark> — alternatively inject `Access-Control-Allow-*` headers at CloudFront without touching S3.
*   If the distribution only serves cached objects, make sure the <mark>CORS headers are part of the cached response</mark> (or vary on `Origin`), otherwise edge nodes may serve a response without them.

If you control both layers, pick **one** owner for CORS headers (S3 *or* CloudFront) to avoid conflicting values.

## FAQ

**Does enabling CORS expose my bucket to everyone?**
No. CORS only governs which *browser origins* may read responses. It is separate from bucket policy/public access—keep those locked down.

**Do I need CORS for simple `<img>` or `<link>` tags?**
No. CORS matters for `fetch`/XHR, fonts loaded cross-origin, and canvas/media reads.

**Why does `curl` work but the browser fails?**
`curl` doesn't enforce CORS—only browsers do. Always reproduce with the browser's Network tab.

**My rule allows `*` origin but credentials still fail.**
When the request uses cookies or HTTP auth (`credentials: 'include'`), `Access-Control-Allow-Origin: *` is rejected—you must echo the specific origin and set `Access-Control-Allow-Credentials: true`.

**How long do S3 CORS changes take to apply?**
Almost immediately for new requests, but browsers cache preflight responses (typically up to a few hours). Test in a fresh tab or with cache disabled.
