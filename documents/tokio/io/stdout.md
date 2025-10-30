**tokio > io > stdout**

# Module: io::stdout

## Contents

**Structs**

- [`Stdout`](#stdout) - A handle to the standard output stream of a process.

**Functions**

- [`stdout`](#stdout) - Constructs a new handle to the standard output of the current process.

---

## tokio::io::stdout::Stdout

*Struct*

A handle to the standard output stream of a process.

Concurrent writes to stdout must be executed with care: Only individual
writes to this [`AsyncWrite`] are guaranteed to be intact. In particular
you should be aware that writes using [`write_all`] are not guaranteed
to occur as a single write, so multiple threads writing data with
[`write_all`] may result in interleaved output.

Created by the [`stdout`] function.

[`stdout`]: stdout()
[`AsyncWrite`]: AsyncWrite
[`write_all`]: crate::io::AsyncWriteExt::write_all()

# Examples

```
use tokio::io::{self, AsyncWriteExt};

#[tokio::main]
async fn main() -> io::Result<()> {
    let mut stdout = io::stdout();
    stdout.write_all(b"Hello world!").await?;
    Ok(())
}
```

The following is an example of using `stdio` with loop.

```
use tokio::io::{self, AsyncWriteExt};

#[tokio::main]
async fn main() {
    let messages = vec!["hello", " world\n"];

    // When you use `stdio` in a loop, it is recommended to create
    // a single `stdio` instance outside the loop and call a write
    // operation against that instance on each loop.
    //
    // Repeatedly creating `stdout` instances inside the loop and
    // writing to that handle could result in mangled output since
    // each write operation is handled by a different blocking thread.
    let mut stdout = io::stdout();

    for message in &messages {
        stdout.write_all(message.as_bytes()).await.unwrap();
        stdout.flush().await.unwrap();
    }
}
```

**Trait Implementations:**

- **AsRawFd**
  - `fn as_raw_fd(self: &Self) -> RawFd`
- **AsFd**
  - `fn as_fd(self: &Self) -> BorrowedFd`
- **Debug**
  - `fn fmt(self: &Self, f: & mut $crate::fmt::Formatter) -> $crate::fmt::Result`
- **AsyncWrite**
  - `fn poll_write(self: Pin<& mut Self>, cx: & mut Context, buf: &[u8]) -> Poll<io::Result<usize>>`
  - `fn poll_flush(self: Pin<& mut Self>, cx: & mut Context) -> Poll<Result<(), io::Error>>`
  - `fn poll_shutdown(self: Pin<& mut Self>, cx: & mut Context) -> Poll<Result<(), io::Error>>`



## tokio::io::stdout::stdout

*Function*

Constructs a new handle to the standard output of the current process.

The returned handle allows writing to standard out from the within the
Tokio runtime.

Concurrent writes to stdout must be executed with care: Only individual
writes to this [`AsyncWrite`] are guaranteed to be intact. In particular
you should be aware that writes using [`write_all`] are not guaranteed
to occur as a single write, so multiple threads writing data with
[`write_all`] may result in interleaved output.

[`AsyncWrite`]: AsyncWrite
[`write_all`]: crate::io::AsyncWriteExt::write_all()

# Examples

```
use tokio::io::{self, AsyncWriteExt};

#[tokio::main]
async fn main() -> io::Result<()> {
    let mut stdout = io::stdout();
    stdout.write_all(b"Hello world!").await?;
    Ok(())
}
```

The following is an example of using `stdio` with loop.

```
use tokio::io::{self, AsyncWriteExt};

#[tokio::main]
async fn main() {
    let messages = vec!["hello", " world\n"];

    // When you use `stdio` in a loop, it is recommended to create
    // a single `stdio` instance outside the loop and call a write
    // operation against that instance on each loop.
    //
    // Repeatedly creating `stdout` instances inside the loop and
    // writing to that handle could result in mangled output since
    // each write operation is handled by a different blocking thread.
    let mut stdout = io::stdout();

    for message in &messages {
        stdout.write_all(message.as_bytes()).await.unwrap();
        stdout.flush().await.unwrap();
    }
}
```

```rust
fn stdout() -> Stdout
```



