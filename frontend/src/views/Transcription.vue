<template>
  <div class="transcription-page fade-in">
    <div class="page-header">
      <h1>Audio Transcription</h1>
      <p>Upload audio files and get accurate transcriptions for Tigrinya and Amharic</p>
    </div>

    <div class="transcription-container">
      <!-- Upload Section -->
      <div class="card" v-if="!transcriptionResult">
        <div class="card-header">
          <h2 class="card-title">Upload Audio File</h2>
        </div>
        
        <AudioUploader 
          @file-selected="handleFileSelected"
          @file-removed="handleFileRemoved"
        />

        <div v-if="uploadedFile" class="transcription-options">
          <div class="form-group">
            <label class="form-label">Source Language</label>
            <select v-model="selectedLanguage" class="form-control form-select">
              <option value="auto">Auto-detect</option>
              <option value="ti">Tigrinya</option>
              <option value="am">Amharic</option>
            </select>
          </div>

          <button 
            @click="startTranscription" 
            :disabled="isTranscribing"
            class="btn btn-primary"
          >
            <span v-if="isTranscribing">Transcribing...</span>
            <span v-else>Start Transcription</span>
          </button>
        </div>

        <div v-if="isTranscribing" class="transcription-progress">
          <div class="progress">
            <div class="progress-bar" :style="{ width: progress + '%' }"></div>
          </div>
          <p class="text-center">Processing audio file... This may take a few minutes.</p>
        </div>
      </div>

      <!-- Results Section -->
      <div v-if="transcriptionResult" class="transcription-results">
        <div class="card">
          <div class="card-header">
            <h2 class="card-title">Transcription Results</h2>
            <div class="result-actions">
              <button @click="resetTranscription" class="btn btn-secondary">
                New Transcription
              </button>
              <button @click="copyToClipboard" class="btn btn-success">
                Copy Text
              </button>
            </div>
          </div>

          <div class="result-info">
            <div class="info-item">
              <strong>Language:</strong> {{ transcriptionResult.language }}
            </div>
            <div class="info-item">
              <strong>Confidence:</strong> {{ (transcriptionResult.confidence * 100).toFixed(1) }}%
            </div>
            <div class="info-item">
              <strong>Duration:</strong> {{ formatDuration(transcriptionResult.duration) }}
            </div>
          </div>

          <div class="transcription-text">
            <h3>Transcribed Text</h3>
            <div class="text-content" contenteditable="true" @input="updateTranscription">
              {{ transcriptionResult.text }}
            </div>
          </div>

          <div class="segments-section">
            <h3>Segments with Timing</h3>
            <div class="segments-list">
              <div 
                v-for="segment in transcriptionResult.segments" 
                :key="segment.id"
                class="segment-item"
                @click="playSegment(segment)"
              >
                <div class="segment-time">
                  {{ formatTime(segment.start_time) }} - {{ formatTime(segment.end_time) }}
                </div>
                <div class="segment-text">{{ segment.text }}</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Error Display -->
      <div v-if="error" class="alert alert-danger">
        {{ error }}
      </div>
    </div>
  </div>
</template>

<script>
import AudioUploader from '@/components/AudioUploader.vue'
import transcriptionService from '@/services/transcription'

export default {
  name: 'Transcription',
  components: {
    AudioUploader
  },
  data() {
    return {
      uploadedFile: null,
      selectedLanguage: 'auto',
      isTranscribing: false,
      transcriptionResult: null,
      error: null,
      progress: 0
    }
  },
  methods: {
    handleFileSelected(file) {
      this.uploadedFile = file
      this.error = null
    },
    
    handleFileRemoved() {
      this.uploadedFile = null
      this.transcriptionResult = null
      this.error = null
    },
    
    async startTranscription() {
      if (!this.uploadedFile) {
        this.error = 'Please select an audio file first'
        return
      }
      
      this.isTranscribing = true
      this.error = null
      this.progress = 0
      
      try {
        // Simulate progress
        const progressInterval = setInterval(() => {
          if (this.progress < 90) {
            this.progress += Math.random() * 10
          }
        }, 1000)
        
        // Upload file
        const uploadResult = await transcriptionService.uploadAudio(this.uploadedFile)
        
        // Transcribe
        const transcriptionData = await transcriptionService.transcribeAudio(
          uploadResult.file_id,
          this.selectedLanguage
        )
        
        clearInterval(progressInterval)
        this.progress = 100
        
        this.transcriptionResult = {
          text: transcriptionData.transcription,
          segments: transcriptionData.segments,
          language: transcriptionData.language,
          confidence: transcriptionData.confidence,
          duration: this.uploadedFile.duration || 0
        }
        
      } catch (err) {
        this.error = err.response?.data?.error || 'Transcription failed. Please try again.'
        console.error('Transcription error:', err)
      } finally {
        this.isTranscribing = false
        this.progress = 0
      }
    },
    
    resetTranscription() {
      this.transcriptionResult = null
      this.uploadedFile = null
      this.error = null
    },
    
    copyToClipboard() {
      if (this.transcriptionResult) {
        navigator.clipboard.writeText(this.transcriptionResult.text)
          .then(() => {
            // Show success message
            alert('Text copied to clipboard!')
          })
          .catch(err => {
            console.error('Failed to copy text:', err)
          })
      }
    },
    
    updateTranscription(event) {
      if (this.transcriptionResult) {
        this.transcriptionResult.text = event.target.textContent
      }
    },
    
    playSegment(segment) {
      // TODO: Implement audio playback for specific segment
      console.log('Play segment:', segment)
    },
    
    formatTime(seconds) {
      const mins = Math.floor(seconds / 60)
      const secs = Math.floor(seconds % 60)
      return `${mins}:${secs.toString().padStart(2, '0')}`
    },
    
    formatDuration(seconds) {
      if (!seconds) return 'Unknown'
      const mins = Math.floor(seconds / 60)
      const secs = Math.floor(seconds % 60)
      return `${mins}m ${secs}s`
    }
  }
}
</script>

<style scoped>
.transcription-page {
  max-width: 1200px;
  margin: 0 auto;
}

.page-header {
  text-align: center;
  margin-bottom: 2rem;
}

.page-header h1 {
  margin-bottom: 0.5rem;
  color: var(--gray-800);
}

.page-header p {
  color: var(--gray-600);
  font-size: 1.1rem;
}

.transcription-container {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.transcription-options {
  margin-top: 2rem;
  padding-top: 2rem;
  border-top: 1px solid var(--gray-200);
}

.transcription-progress {
  margin-top: 2rem;
  text-align: center;
}

.transcription-results {
  width: 100%;
}

.result-actions {
  display: flex;
  gap: 1rem;
  margin-top: 1rem;
}

.result-info {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1rem;
  margin-bottom: 2rem;
  padding: 1rem;
  background: var(--gray-100);
  border-radius: var(--border-radius);
}

.info-item {
  text-align: center;
}

.info-item strong {
  display: block;
  margin-bottom: 0.25rem;
  color: var(--gray-700);
}

.transcription-text {
  margin-bottom: 2rem;
}

.text-content {
  min-height: 150px;
  padding: 1rem;
  border: 1px solid var(--gray-300);
  border-radius: var(--border-radius);
  background: var(--white);
  font-size: 1.1rem;
  line-height: 1.6;
  white-space: pre-wrap;
  word-wrap: break-word;
}

.text-content:focus {
  outline: none;
  border-color: var(--primary-color);
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

.segments-section h3 {
  margin-bottom: 1rem;
}

.segments-list {
  max-height: 400px;
  overflow-y: auto;
  border: 1px solid var(--gray-200);
  border-radius: var(--border-radius);
}

.segment-item {
  display: flex;
  padding: 1rem;
  border-bottom: 1px solid var(--gray-200);
  cursor: pointer;
  transition: var(--transition);
}

.segment-item:hover {
  background: var(--gray-100);
}

.segment-item:last-child {
  border-bottom: none;
}

.segment-time {
  min-width: 120px;
  font-weight: 500;
  color: var(--primary-color);
  margin-right: 1rem;
}

.segment-text {
  flex: 1;
  line-height: 1.5;
}

@media (max-width: 768px) {
  .result-actions {
    flex-direction: column;
  }
  
  .result-info {
    grid-template-columns: 1fr;
  }
  
  .segment-item {
    flex-direction: column;
  }
  
  .segment-time {
    margin-right: 0;
    margin-bottom: 0.5rem;
  }
}
</style> 