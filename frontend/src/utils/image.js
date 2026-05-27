export const uploadUrl = '/api/file/upload'
export const uploadHeaders = () => {
  const token = localStorage.getItem('token')
  return token ? { Authorization: `Bearer ${token}` } : {}
}

export function getImageUrl(path) {
  if (!path) return ''
  if (/^https?:/i.test(path)) return path
  if (path.startsWith('/upload/')) return path
  if (path.startsWith('upload/')) return '/' + path
  return '/upload/' + path
}

export function getFirstImage(images, fallback = '') {
  if (!images) return fallback
  if (Array.isArray(images) && images.length) return getImageUrl(images[0])
  if (typeof images === 'string') {
    try {
      const arr = JSON.parse(images)
      if (Array.isArray(arr) && arr.length) return getImageUrl(arr[0])
    } catch (_) {
      const first = images.split(',')[0]
      if (first) return getImageUrl(first.trim())
    }
  }
  return fallback
}
