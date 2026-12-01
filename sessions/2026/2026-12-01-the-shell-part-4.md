# Session #004 — The Shell (Part 4)

## Objective

Starting Exercises on the MIT Missing Semester: The Shell. I want to practice what I have learned so far and understand how to use the shell effectively.

## Activities

- Exercise section of [MIT Missing Semester: The Shell](https://missing.csail.mit.edu/2026/course-shell/).

## What I learned

What did I understand?

- `ls` vs `ls -l`
- `drwxrwxr-x 46 root admin 1472 Nov 30 11:50 Applications`
- glob: A limited pattern matching technique using wildcards, less powerful than a regular expression

## Notes

### 🗂️ `ls` vs `ls -l`

The primary difference is that **`ls`** provides a simple list of filenames, while **`ls -l`** uses the "long format" to display detailed metadata for each item.

- **`ls` Output**: Displays only the **names** of files and directories in the current working directory, offering a quick overview without additional attributes.
- **`ls -l` Output**: Displays a detailed list including **file type** (e.g., `-` for file, `d` for directory), **permissions** (read/write/execute), **hard link count**, **owner**, **group**, **size** (in bytes), and **last modification time**.

In summary, use **`ls`** for a concise list of contents and **`ls -l`** when you need to inspect file properties, ownership, or permissions.

### 🗂️ Permission code

The string **`drwxrwxr-x 46 root admin 1472 Nov 30 11:50 Applications`** describes a directory named **Applications** on a macOS system, as indicated by the group ownership **`admin`** and the specific permission structure.

**`drwxrwxr-x`** breaks down into:

- **`d`**: The first character indicates this is a **directory**, not a regular file.
- **`rwx`**: The **owner** (`root`) has full permissions: **read** (list contents), **write** (create/delete files), and **execute** (traverse/access files).
- **`rwx`**: The **group** (`admin`) also has full permissions: **read**, **write**, and **execute**. This allows any user in the `admin` group to modify the contents of the Applications directory.
- **`r-x`**: **Others** (users who are neither the owner nor in the `admin` group) have **read** and **execute** permissions only. They can view and open files but cannot create or delete anything in this directory.

| Position | Meaning                                            |
| -------- | -------------------------------------------------- |
| `d`      | file type = **directory**                          |
| `rwx`    | **owner** can read, write, and enter the directory |
| `rwx`    | **group** can read, write, and enter the directory |
| `r-x`    | **others** can read and enter, but **not write**   |

The first character can be any of these:

| Character | File Type                            | Typical Example    |
| --------- | ------------------------------------ | ------------------ |
| `-`       | Regular file                         | `notes.txt`        |
| `d`       | Directory                            | `/home`            |
| `l`       | Symbolic link                        | `ln -s` target     |
| `c`       | Character device                     | `/dev/tty`         |
| `b`       | Block device                         | `/dev/sda`         |
| `p`       | Named pipe (FIFO)                    | `mkfifo` output    |
| `s`       | Socket                               | `/run/docker.sock` |
| `D`       | Door _(Solaris only, rare on Linux)_ | —                  |

On a typical Linux system you'll mostly encounter **`-`**, **`d`**, and **`l`**; the rest appear in `/dev` or for inter-process communication.

The remaining fields indicate:

- **`46`**: The number of hard links to this directory.
- **`root`**: The user owner of the directory.
- **`admin`**: The group owner.
- **`1472`**: The size of the directory metadata in bytes.
- **`Nov 30 11:50`**: The timestamp of the last modification.
- **`Applications`**: The name of the directory.

## Exercises

- `ls -l /`
  - Result: `drwxrwxr-x 46 root admin 1472 Nov 30 11:50 Applications`
  - The first 10 characters shows the permissions code of the owner , group and other users of the file type (regular file, directory, symbolic link, ..)
- `find ~/Downloads -type f -name "*.zip" -mtime +30`
  - `*.zip`: is a glob - pattern matching technique

## Experiments / Implementation

What did I build, test, or investigate?

- see Exercises section aboves

## Problems encountered

What needs further investigation?
N/A

## References

- [Chapter 34. Gotchas](https://tldp.org/LDP/abs/html/gotchas.html)
- [Pattern Matching](https://www.gnu.org/software/bash/manual/html_node/Pattern-Matching.html)

## Outcome

What did I accomplish?

N/A

## Next exploration

What might I work on next?

- Continue exercises on the the shell
