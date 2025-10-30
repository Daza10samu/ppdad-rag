**tokio > sync > mpsc > error**

# Module: sync::mpsc::error

## Contents

**Structs**

- [`SendError`](#senderror) - Error returned by the `Sender`.

**Enums**

- [`SendTimeoutError`](#sendtimeouterror) - Error returned by [`Sender::send_timeout`](super::Sender::send_timeout)].
- [`TryRecvError`](#tryrecverror) - Error returned by `try_recv`.
- [`TrySendError`](#trysenderror) - This enumeration is the list of the possible error outcomes for the

---

## tokio::sync::mpsc::error::SendError

*Struct*

Error returned by the `Sender`.

**Generic Parameters:**
- T

**Tuple Struct**: `(T)`

**Traits:** Error, Eq, Copy

**Trait Implementations:**

- **PartialEq**
  - `fn eq(self: &Self, other: &SendError<T>) -> bool`
- **Clone**
  - `fn clone(self: &Self) -> SendError<T>`
- **Debug**
  - `fn fmt(self: &Self, f: & mut fmt::Formatter) -> fmt::Result`
- **Display**
  - `fn fmt(self: &Self, fmt: & mut fmt::Formatter) -> fmt::Result`



## tokio::sync::mpsc::error::SendTimeoutError

*Enum*

Error returned by [`Sender::send_timeout`](super::Sender::send_timeout)].

**Generic Parameters:**
- T

**Variants:**
- `Timeout(T)` - The data could not be sent on the channel because the channel is
- `Closed(T)` - The receive half of the channel was explicitly closed or has been

**Methods:**

- `fn into_inner(self: Self) -> T` - Consume the `SendTimeoutError`, returning the unsent value.

**Traits:** Error, Eq, Copy

**Trait Implementations:**

- **Debug**
  - `fn fmt(self: &Self, f: & mut fmt::Formatter) -> fmt::Result`
- **Display**
  - `fn fmt(self: &Self, fmt: & mut fmt::Formatter) -> fmt::Result`
- **PartialEq**
  - `fn eq(self: &Self, other: &SendTimeoutError<T>) -> bool`
- **Clone**
  - `fn clone(self: &Self) -> SendTimeoutError<T>`



## tokio::sync::mpsc::error::TryRecvError

*Enum*

Error returned by `try_recv`.

**Variants:**
- `Empty` - This **channel** is currently empty, but the **Sender**(s) have not yet
- `Disconnected` - The **channel**'s sending half has become disconnected, and there will

**Traits:** Eq, Copy, Error

**Trait Implementations:**

- **Display**
  - `fn fmt(self: &Self, fmt: & mut fmt::Formatter) -> fmt::Result`
- **PartialEq**
  - `fn eq(self: &Self, other: &TryRecvError) -> bool`
- **Clone**
  - `fn clone(self: &Self) -> TryRecvError`
- **Debug**
  - `fn fmt(self: &Self, f: & mut $crate::fmt::Formatter) -> $crate::fmt::Result`



## tokio::sync::mpsc::error::TrySendError

*Enum*

This enumeration is the list of the possible error outcomes for the
[`try_send`](super::Sender::try_send) method.

**Generic Parameters:**
- T

**Variants:**
- `Full(T)` - The data could not be sent on the channel because the channel is
- `Closed(T)` - The receive half of the channel was explicitly closed or has been

**Methods:**

- `fn into_inner(self: Self) -> T` - Consume the `TrySendError`, returning the unsent value.

**Traits:** Eq, Copy, Error

**Trait Implementations:**

- **PartialEq**
  - `fn eq(self: &Self, other: &TrySendError<T>) -> bool`
- **Clone**
  - `fn clone(self: &Self) -> TrySendError<T>`
- **Debug**
  - `fn fmt(self: &Self, f: & mut fmt::Formatter) -> fmt::Result`
- **From**
  - `fn from(src: SendError<T>) -> TrySendError<T>`
- **Display**
  - `fn fmt(self: &Self, fmt: & mut fmt::Formatter) -> fmt::Result`



