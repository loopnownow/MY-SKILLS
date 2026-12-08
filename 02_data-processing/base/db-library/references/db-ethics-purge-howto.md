# DB ethics purge — reusable procedure

**Absorbed:** t2922u keep harvest (extract 1). Scripts park: `{DEL}\_keep-do-not-purge\_by-function\db-ethics-purge-20261113\` (read bodies only).

**来源脚本：** purge_ethics.py + check_after.py（本轮只读脚本正文，未打开 backup/OTHERSdb 内容进报告）。
**政策口径（2026-11-13）：** DB 中不再收纳伦理——伦理申请/批件/知情同意/审批表不得入家族库。

## elements
- 目标库：{RAW}\Family\OTHERS\_PHI\OTHERSdb（实例路径以当轮为准）
- 识别键：project.slug='ethics'
- 连带表：doc / sheet / fact（按 project_id / doc_ids 级联）
- 批次落点：{DEL}/_by-function/<batch>/ 含 backup/（整库备份）、dump/（被删行导出）、脚本自身
- 幂等：若 project.slug='ethics' 已不存在 → 报告并 exit 0

## process
1. 建批次夹 backup/ + dump/。
2. 先整库备份到 backup/（记 sha256），再导出将被删除的行到 dump/（如 REMOVED-db-ethics.tsv）。
3. 删 project.slug='ethics' 及其 doc/sheet/fact 行；修 meta；VACUUM。
4. 用只读 URI 跑 check_after.py：对 doc.rel_path / project.slug|leaf / sheet.name 扫关键词族（伦理/ethics/知情同意/批件/审查申请）。
5. 台账：批次名、sha、条数、日期；不把伦理原件搬进 GitHub / 技能仓。

## cautions
- 本过程动的是家族库内错误收录的伦理材料索引，不是 {DEL} 清空，也不是批件实体删除授权。
- 备份文件属唯一/史证，落 keep 后 H2 留 keep，不得当收获剩余件丢进 harvested。
- 不在聊天/报告中展开批件 PDF/知情同意正文。
- 活路径不得再把伦理材料写回家族 db；批件 SSOT 在 {lib_root}\ethics\。
