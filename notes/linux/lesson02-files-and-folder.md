## Lesson 2: Files and Folders

**Quick answers to Lesson 1:** (1) `pwd` (2) varies; `ls -A` lists them (3) `cd /usr/bin`, then `cd` (4) `ls -S` (5) `cd ../../etc`

### Core commands

| Command | What it does | Example |
|---|---|---|
| `mkdir` | Make a folder | `mkdir projects` |
| `touch` | Create an empty file | `touch notes.txt` |
| `cp` | Copy | `cp notes.txt backup.txt` |
| `mv` | Move or rename | `mv backup.txt old.txt` |
| `rm` | Delete a file | `rm old.txt` |
| `rmdir` | Delete an empty folder | `rmdir empty` |

Two options you'll use often:
- `mkdir -p a/b/c` creates nested folders in one go.
- `cp -r folder copy` copies a folder and everything inside it.

⚠️ **`rm` has no recycle bin.** `rm -r folder` deletes a whole folder permanently. Check with `pwd` and `ls` first, and use `rm -i` to be asked before each deletion.

### Wildcards
These match several files at once:
- `*` matches any number of characters: `ls *.txt`
- `?` matches exactly one character: `ls file?.txt`

---

## Practice
```bash
cd
mkdir -p linux-course/lesson2
cd linux-course/lesson2

mkdir docs images
touch file1.txt file2.txt file3.txt photo.jpg
ls

mv photo.jpg images/
cp file1.txt docs/
mv file2.txt report.txt
ls -R              # show everything, including subfolders

rm -i file3.txt    # type y to confirm
```

## Challenges
Work inside `~/linux-course/lesson2`.

1. **Easy:** Create a folder called `backup`.
2. **Easy:** Copy `report.txt` into `backup` as `report.bak`.
3. **Medium:** Create `school/math/algebra` with one command.
4. **Medium:** Create `log1.log`, `log2.log` and `log3.log`, then move all three into `docs` with one `mv` command.
5. **Hero:** Create 10 files named `test1` to `test10` with one short command. *Hint: look up `{1..10}`.*
