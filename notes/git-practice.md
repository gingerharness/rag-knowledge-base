# Git 上传练习 01｜完整参考答案

> 本文件已经填写完整参考答案，可用于复习概念。Git 的上传操作仍需你亲自执行，执行后再把真实 Commit 编号写入第六部分。

## 基本信息

- 完成日期：2026年12月23日
- 本次练习文件名：`notes/git-practice.md`

## 一、用一句话解释

1. `Ctrl + S` 和 `git commit` 有什么区别？

   我的答案：`Ctrl + S` 只是把正在编辑的内容保存到电脑；`git commit` 会把已经暂存的修改保存为本地 Git 历史中的一个版本。

2. 为什么执行了 `git commit` 以后还要执行 `git push`？

   我的答案：`commit` 只是在电脑本地保存一个版本；`push` 才会把这个版本上传到 GitHub。

3. `git add` 是在上传文件吗？它真正做了什么？

   我的答案：不是。`git add` 不会上传文件，而是选择要放进下一次 Commit 的修改，把它们放入暂存区。

4. `.venv` 和 `__pycache__` 为什么不需要上传到 GitHub？

   我的答案：它们不是项目源代码，而是可以重新生成的本地环境或缓存。`.venv` 可以根据 `requirements.txt` 重新安装，`__pycache__` 会在运行 Python 时自动重新生成，所以不需要交给 Git 记录。

## 二、看懂 Git 状态

说明下列符号分别代表什么：

1. `?? notes/git-practice.md`

   我的答案：Git 发现了一个尚未被跟踪的新文件，它还没有执行过 `git add`。

2. `M README.md`

   我的答案：一个原来已经被 Git 跟踪的文件发生了修改。

3. `A notes/git-practice.md`

   我的答案：新文件已经执行过 `git add`，进入了暂存区，准备放进下一次 Commit。

## 三、命令排序

请把下面五条命令按正确顺序填入：

```text
git status
git add notes/git-practice.md
git commit -m "study: complete Git upload practice"
git push
git status
```

正确顺序：

1. `git status`
2. `git add notes/git-practice.md`
3. `git commit -m "study: complete Git upload practice"`
4. `git push`
5. `git status`

顺序说明：

- 第一条 `git status` 用来确认新文件存在；
- `git add` 把文件放入暂存区；
- `git commit` 在电脑上生成本地版本；
- `git push` 把本地 Commit 上传到 GitHub；
- 最后一条 `git status` 用来验证本地和 GitHub 已同步。

## 四、判断对错

在括号里填写“对”或“错”：

1. 在 VS Code 按 `Ctrl + S` 保存后，文件就已经出现在 GitHub。（　错　）

2. `git commit` 成功后，如果还没有 `git push`，GitHub 上看不到这个新 Commit。（　对　）

3. 只要把 `.env` 写入 `.gitignore`，就可以放心把 API Key 写进 README。（　错　）

4. `git push` 完成后，`git status` 显示 `working tree clean`，表示本地没有尚未提交的修改。（　对　）

## 五、实际提交前检查

完成答题后，逐项勾选：

- [x] 我只修改了 `notes/git-practice.md`
- [x] 我已按 `Ctrl + S` 保存文件
- [x] 回答中没有密码、API Key 或个人敏感信息
- [x] 我准备先确认答案，再决定是否提交
- [x] 我知道提交后 GitHub 上应出现本文件

## 六、执行后的正确结果

以下内容说明操作成功时应看到的结果。真实 Commit 编号必须等执行 `git commit` 后才能确定，不能提前写死：

- 本地 Commit 说明：

  ```text
  study: complete Git upload practice
  ```

- 本地 Commit 编号（前 7 位）：执行 `git commit` 后，从类似 `[main 1a2b3c4]` 的输出中记录实际编号。

- `git push` 成功时的关键结果：

  ```text
  main -> main
  ```

- 最后 `git status` 的正确结果：

  ```text
  On branch main
  Your branch is up to date with 'origin/main'.
  nothing to commit, working tree clean
  ```

- GitHub 上应能看到：

  ```text
  notes/git-practice.md
  ```

- `.venv` 和 `app/__pycache__` 不应出现在 GitHub 仓库中。
