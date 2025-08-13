import api from './api'

export const transcriptionService = {
  // Upload audio file
  async uploadAudio(file) {
    const formData = new FormData()
    formData.append('file', file)
    
    const response = await api.post('/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    
    return response.data
  },
  
  // Transcribe audio file
  async transcribeAudio(fileId, language = 'auto') {
    const response = await api.post('/transcribe', {
      file_id: fileId,
      language: language
    })
    
    return response.data
  },
  
  // Get supported languages
  async getLanguages() {
    const response = await api.get('/languages')
    return response.data
  },
  
  // Get API status
  async getStatus() {
    const response = await api.get('/status')
    return response.data
  },
  
  // Translate text
  async translateText({ text, source_language, target_language }) {
    const response = await api.post('/translate', {
      text,
      source_language,
      target_language
    })
    
    return response.data
  }
}

export default transcriptionService 