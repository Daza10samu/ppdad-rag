**tokio > io > util > copy_buf**

# Module: io::util::copy_buf

## Contents

**Functions**

- [`copy_buf`](#copy_buf) - Asynchronously copies the entire contents of a reader into a writer.

---

## tokio::io::util::copy_buf::copy_buf

*Function*

Asynchronously copies the entire contents of a reader into a writer.

This function returns a future that will continuously read data from
`reader` and then write it into `writer` in a streaming fashion until
`reader` returns EOF or fails.

On success, the total number of bytes that were copied from `reader` to
`writer` is returned.

This is a [`tokio::io::copy`] alternative for [`AsyncBufRead`] readers
with no extra buffer allocation, since [`AsyncBufRead`] allow access
to the reader's inner buffer.

[`tokio::io::copy`]: crate::io::copy
[`AsyncBufRead`]: crate::io::AsyncBufRead

# Errors

The returned future will finish with an error will return an error
immediately if any call to `poll_fill_buf` or `poll_write` returns an
error.

# Examples

```
use tokio::io;

# async fn dox() -> std::io::Result<()> {
let mut reader: &[u8] = b"hello";
let mut writer: Vec<u8> = vec![];

io::copy_buf(&mut reader, &mut writer).await?;

assert_eq!(b"hello", &writer[..]);
# Ok(())
# }
```

```rust
fn copy_buf<'a, R, W>(reader: &'a  mut R, writer: &'a  mut W) -> io::Result<u64>
```



