# 语义检索

<div class="semantic-hero">
  <p class="wiki-kicker">LOCAL RETRIEVAL CONSOLE</p>
  <h2>用自己的话查原文</h2>
  <p>结合中文语义和关键词，从本地索引中返回五段相关原文。首次查询需加载约 35 MB 模型，之后在浏览器本地计算。</p>
</div>

<form id="semantic-form" role="search">
  <label for="semantic-query">你的问题</label>
  <div class="semantic-input">
    <input type="search" required maxlength="500" id="semantic-query" placeholder="例如，经济不足时队友说的 eco 是什么意思？">
    <button type="submit" class="md-button md-button--primary">检索</button>
  </div>
</form>
<p id="semantic-status" class="semantic-status" role="status" aria-live="polite"></p>
<ol id="semantic-results"></ol>

<div class="semantic-examples" aria-label="示例问题">
  <span>试试：</span>
  <button type="button" data-query="爪子刀 P4 和蓝宝石怎么区分？">爪子刀 P4 和蓝宝石怎么区分？</button>
  <button type="button" data-query="悠悠有品现在卖 CS2 饰品收多少手续费？">悠悠有品现在卖 CS2 饰品收多少手续费？</button>
  <button type="button" data-query="Mirage 默认控图怎么分工？">Mirage 默认控图怎么分工？</button>
</div>

<link rel="stylesheet" href="../assets/semantic/search.css">
<script type="module" src="../assets/semantic/search.js"></script>
