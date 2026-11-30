# 语义检索

输入中文问题，查找知识库中意思最接近的五段原文。首次查询需加载约 35 MB 的模型与推理组件，之后由浏览器本地计算。

<form id="semantic-form" role="search">
  <label for="semantic-query">你的问题</label>
  <div class="semantic-input">
    <input type="search" required maxlength="500" id="semantic-query" placeholder="例如，经济不足时队友说的 eco 是什么意思？">
    <button type="submit" class="md-button md-button--primary">检索</button>
  </div>
</form>
<p id="semantic-status" role="status" aria-live="polite"></p>
<ol id="semantic-results"></ol>

<link rel="stylesheet" href="../assets/semantic/search.css">
<script type="module" src="../assets/semantic/search.js"></script>
