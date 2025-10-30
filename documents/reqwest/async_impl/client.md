**reqwest > async_impl > client**

# Module: async_impl::client

## Contents

**Structs**

- [`Client`](#client) - An asynchronous `Client` to make Requests with.
- [`ClientBuilder`](#clientbuilder) - A `ClientBuilder` can be used to create a `Client` with custom configuration.
- [`Pending`](#pending)

---

## reqwest::async_impl::client::Client

*Struct*

An asynchronous `Client` to make Requests with.

The Client has various configuration values to tweak, but the defaults
are set to what is usually the most commonly desired value. To configure a
`Client`, use `Client::builder()`.

The `Client` holds a connection pool internally, so it is advised that
you create one and **reuse** it.

You do **not** have to wrap the `Client` in an [`Rc`] or [`Arc`] to **reuse** it,
because it already uses an [`Arc`] internally.

[`Rc`]: std::rc::Rc

**Methods:**

- `fn new() -> Client` - Constructs a new `Client`.
- `fn builder() -> ClientBuilder` - Creates a `ClientBuilder` to configure a `Client`.
- `fn get<U>(self: &Self, url: U) -> RequestBuilder` - Convenience method to make a `GET` request to a URL.
- `fn post<U>(self: &Self, url: U) -> RequestBuilder` - Convenience method to make a `POST` request to a URL.
- `fn put<U>(self: &Self, url: U) -> RequestBuilder` - Convenience method to make a `PUT` request to a URL.
- `fn patch<U>(self: &Self, url: U) -> RequestBuilder` - Convenience method to make a `PATCH` request to a URL.
- `fn delete<U>(self: &Self, url: U) -> RequestBuilder` - Convenience method to make a `DELETE` request to a URL.
- `fn head<U>(self: &Self, url: U) -> RequestBuilder` - Convenience method to make a `HEAD` request to a URL.
- `fn request<U>(self: &Self, method: Method, url: U) -> RequestBuilder` - Start building a `Request` with the `Method` and `Url`.
- `fn execute(self: &Self, request: Request) -> impl Trait` - Executes a `Request`.

**Trait Implementations:**

- **Debug**
  - `fn fmt(self: &Self, f: & mut fmt::Formatter) -> fmt::Result`
- **Default**
  - `fn default() -> Self`
- **Clone**
  - `fn clone(self: &Self) -> Client`
- **Service**
  - `fn poll_ready(self: & mut Self, _cx: & mut Context) -> Poll<Result<(), <Self as >::Error>>`
  - `fn call(self: & mut Self, req: Request) -> <Self as >::Future`



## reqwest::async_impl::client::ClientBuilder

*Struct*

A `ClientBuilder` can be used to create a `Client` with custom configuration.

**Methods:**

- `fn new() -> Self` - Constructs a new `ClientBuilder`.
- `fn build(self: Self) -> crate::Result<Client>` - Returns a `Client` that uses this `ClientBuilder` configuration.
- `fn user_agent<V>(self: Self, value: V) -> ClientBuilder` - Sets the `User-Agent` header to be used by this client.
- `fn default_headers(self: Self, headers: HeaderMap) -> ClientBuilder` - Sets the default headers for every request.
- `fn no_gzip(self: Self) -> ClientBuilder` - Disable auto response body gzip decompression.
- `fn no_brotli(self: Self) -> ClientBuilder` - Disable auto response body brotli decompression.
- `fn no_zstd(self: Self) -> ClientBuilder` - Disable auto response body zstd decompression.
- `fn no_deflate(self: Self) -> ClientBuilder` - Disable auto response body deflate decompression.
- `fn redirect(self: Self, policy: redirect::Policy) -> ClientBuilder` - Set a `RedirectPolicy` for this client.
- `fn referer(self: Self, enable: bool) -> ClientBuilder` - Enable or disable automatic setting of the `Referer` header.
- `fn retry(self: Self, policy: crate::retry::Builder) -> ClientBuilder` - Set a request retry policy.
- `fn proxy(self: Self, proxy: Proxy) -> ClientBuilder` - Add a `Proxy` to the list of proxies the `Client` will use.
- `fn no_proxy(self: Self) -> ClientBuilder` - Clear all `Proxies`, so `Client` will use no proxy anymore.
- `fn timeout(self: Self, timeout: Duration) -> ClientBuilder` - Enables a total request timeout.
- `fn read_timeout(self: Self, timeout: Duration) -> ClientBuilder` - Enables a read timeout.
- `fn connect_timeout(self: Self, timeout: Duration) -> ClientBuilder` - Set a timeout for only the connect phase of a `Client`.
- `fn connection_verbose(self: Self, verbose: bool) -> ClientBuilder` - Set whether connections should emit verbose logs.
- `fn pool_idle_timeout<D>(self: Self, val: D) -> ClientBuilder` - Set an optional timeout for idle sockets being kept-alive.
- `fn pool_max_idle_per_host(self: Self, max: usize) -> ClientBuilder` - Sets the maximum idle connection per host allowed in the pool.
- `fn http1_title_case_headers(self: Self) -> ClientBuilder` - Send headers as title case instead of lowercase.
- `fn http1_allow_obsolete_multiline_headers_in_responses(self: Self, value: bool) -> ClientBuilder` - Set whether HTTP/1 connections will accept obsolete line folding for
- `fn http1_ignore_invalid_headers_in_responses(self: Self, value: bool) -> ClientBuilder` - Sets whether invalid header lines should be silently ignored in HTTP/1 responses.
- `fn http1_allow_spaces_after_header_name_in_responses(self: Self, value: bool) -> ClientBuilder` - Set whether HTTP/1 connections will accept spaces between header
- `fn http1_only(self: Self) -> ClientBuilder` - Only use HTTP/1.
- `fn http09_responses(self: Self) -> ClientBuilder` - Allow HTTP/0.9 responses
- `fn tcp_nodelay(self: Self, enabled: bool) -> ClientBuilder` - Set whether sockets have `TCP_NODELAY` enabled.
- `fn local_address<T>(self: Self, addr: T) -> ClientBuilder` - Bind to a local IP Address.
- `fn interface(self: Self, interface: &str) -> ClientBuilder` - Bind connections only on the specified network interface.
- `fn tcp_keepalive<D>(self: Self, val: D) -> ClientBuilder` - Set that all sockets have `SO_KEEPALIVE` set with the supplied duration.
- `fn tcp_keepalive_interval<D>(self: Self, val: D) -> ClientBuilder` - Set that all sockets have `SO_KEEPALIVE` set with the supplied interval.
- `fn tcp_keepalive_retries<C>(self: Self, retries: C) -> ClientBuilder` - Set that all sockets have `SO_KEEPALIVE` set with the supplied retry count.
- `fn unix_socket<impl UnixSocketProvider>(self: Self, path: impl Trait) -> ClientBuilder` - Set that all connections will use this Unix socket.
- `fn add_root_certificate(self: Self, cert: Certificate) -> ClientBuilder` - Add a custom root certificate.
- `fn add_crl(self: Self, crl: CertificateRevocationList) -> ClientBuilder` - Add a certificate revocation list.
- `fn add_crls<impl IntoIterator<Item = CertificateRevocationList>>(self: Self, crls: impl Trait) -> ClientBuilder` - Add multiple certificate revocation lists.
- `fn tls_built_in_root_certs(self: Self, tls_built_in_root_certs: bool) -> ClientBuilder` - Controls the use of built-in/preloaded certificates during certificate validation.
- `fn tls_built_in_webpki_certs(self: Self, enabled: bool) -> ClientBuilder` - Sets whether to load webpki root certs with rustls.
- `fn identity(self: Self, identity: Identity) -> ClientBuilder` - Sets the identity to be used for client certificate authentication.
- `fn danger_accept_invalid_hostnames(self: Self, accept_invalid_hostname: bool) -> ClientBuilder` - Controls the use of hostname verification.
- `fn danger_accept_invalid_certs(self: Self, accept_invalid_certs: bool) -> ClientBuilder` - Controls the use of certificate validation.
- `fn tls_sni(self: Self, tls_sni: bool) -> ClientBuilder` - Controls the use of TLS server name indication.
- `fn min_tls_version(self: Self, version: tls::Version) -> ClientBuilder` - Set the minimum required TLS version for connections.
- `fn max_tls_version(self: Self, version: tls::Version) -> ClientBuilder` - Set the maximum allowed TLS version for connections.
- `fn use_rustls_tls(self: Self) -> ClientBuilder` - Force using the Rustls TLS backend.
- `fn use_preconfigured_tls<impl Any>(self: Self, tls: impl Trait) -> ClientBuilder` - Use a preconfigured TLS backend.
- `fn tls_info(self: Self, tls_info: bool) -> ClientBuilder` - Add TLS information as `TlsInfo` extension to responses.
- `fn https_only(self: Self, enabled: bool) -> ClientBuilder` - Restrict the Client to be used with HTTPS only requests.
- `fn no_hickory_dns(self: Self) -> ClientBuilder` - Disables the hickory-dns async resolver.
- `fn resolve(self: Self, domain: &str, addr: SocketAddr) -> ClientBuilder` - Override DNS resolution for specific domains to a particular IP address.
- `fn resolve_to_addrs(self: Self, domain: &str, addrs: &[SocketAddr]) -> ClientBuilder` - Override DNS resolution for specific domains to particular IP addresses.
- `fn dns_resolver<R>(self: Self, resolver: Arc<R>) -> ClientBuilder` - Override the DNS resolver implementation.
- `fn dns_resolver2<R>(self: Self, resolver: R) -> ClientBuilder` - Override the DNS resolver implementation.
- `fn connector_layer<L>(self: Self, layer: L) -> ClientBuilder` - Adds a new Tower [`Layer`](https://docs.rs/tower/latest/tower/trait.Layer.html) to the

**Trait Implementations:**

- **Debug**
  - `fn fmt(self: &Self, f: & mut fmt::Formatter) -> fmt::Result`
- **Default**
  - `fn default() -> Self`



## reqwest::async_impl::client::Pending

*Struct*



