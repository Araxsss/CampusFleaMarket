/** 去除 HTML 标签，用于列表摘要与空内容校验 */
export function stripHtml(html) {
  if (!html) return ''
  return String(html)
    .replace(/<[^>]+>/g, '')
    .replace(/&nbsp;/gi, ' ')
    .replace(/\s+/g, ' ')
    .trim()
}

export function isHtmlEmpty(html) {
  return !stripHtml(html)
}
