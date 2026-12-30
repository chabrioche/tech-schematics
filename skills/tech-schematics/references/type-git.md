# Git graph

**Best for:** branches, commits and merges: how to work with a feature branch, a release flow, what a rebase does.

**Not for:** the real history of a repository with hundreds of commits: use `git log --graph`.

## Grid

- **One branch for each row, 70 apart.** The main branch is at y=80.
- **Time goes from left to right:** one commit every 100 or more.
- **A commit is a circle of radius 8.**

## How to draw each thing

| Thing | How |
| --- | --- |
| A branch | A line (`ts-wire`). Where a branch starts or is merged, a curve joins the two rows: `C x+50,y1 x+50,y2 x+100,y2`. |
| A commit | A circle on its branch. Its tint says the branch, and the key says so. |
| The name of a branch | In bold: at the left of the main branch, and under the first commit of another branch. |
| A message | A few words above a commit of the main branch, or under a commit of another branch. |
| A tag | A small box (`ts-tool`) above its commit. |

## Rules that keep it true

- **A merge commit is on the branch that receives the merge,** and two lines reach it.
- **A branch starts at a commit, not between two.**
- **Use real names of branches and real messages** if the figure shows a real history. For a method, use short neutral ones.
- **At most 3 branches and about 10 commits.**

## Order of the drawing

1. Branches and curves.
2. Commits.
3. Names of the branches.
4. Messages and tags.
5. The key.

## Anti-patterns

- Time that goes left on one branch and right on another.
- A merge without its commit.
- Hashes that nobody will read.

## Check list

1. Each branch starts at a commit.
2. Each merge has a commit with two lines.
3. Commits are in the order of time, from left to right.

## Example

- `assets/example-git-feature-branch.svg`: a feature branch of two commits, its merge and a tag.
  Its caption: "**Figure 1.** A feature branch and its merge into the main branch."
