<template>
  <div class="audio-uploader">
    <div 
      class="upload-area"
      :class="{ 
        'drag-over': isDragOver, 
        'uploading': isUploading,
        'uploaded': isUploaded 
      }"
      @drop="handleDrop"
      @dragover="handleDragOver"
      @dragleave="handleDragLeave"
      @click="triggerFileInput"
    >
      <input
        ref="fileInput"
        type="file"
        accept="audio/*"
        @change="handleFileSelect"
        class="file-input"
      />
      
      <div class="upload-content">
        <div class="upload-icon">
          <span v-if="!isUploaded">🎤</span>
          <span v-else-if="isUploading" class="pulse">⏳</span>
          <span v-else>✅</span>
        </div>
        
        <h3 v-if="!isUploaded">Upload Audio File</h3>
        <h3 v-else-if="isUploading">Processing...</h3>
        <h3 v-else>File Uploaded!</h3>
        
        <p v-if="!isUploaded">
          Drag and drop your audio file here, or click to browse
        </p>
        <p v-else-if="isUploading">
          Please wait while we process your audio file
        </p>
        <p v-else class="file-info">
          {{ uploadedFile?.name }} ({{ formatFileSize(uploadedFile?.size) }})
        </p>
        
        <div v-if="!isUploaded" class="supported-formats">
          <small>Supported formats: MP3, WAV, M4A, FLAC, OGG, AAC</small>
        </div>
      </div>
    </div>

    <div v-if="error" class="alert alert-danger">
      {{ error }}
    </div>

    <div v-if="isUploaded && uploadedFile" class="upload-actions">
      <button @click="removeFile" class="btn btn-danger">
        Remove File
      </button>
      <button @click="uploadNewFile" class="btn btn-secondary">
        Upload Different File
      </button>
    </div>
  </div>
</template>

<script>
export default {
  name: 'AudioUploader',
  props: {
    maxFileSize: {
      type: Number,
      default: 100 * 1024 * 1024 // 100MB
    }
  },
  data() {
    return {
      isDragOver: false,
      isUploading: false,
      isUploaded: false,
      uploadedFile: null,
      error: null
    }
  },
  methods: {
    handleDragOver(e) {
      e.preventDefault()
      this.isDragOver = true
    },
    
    handleDragLeave(e) {
      e.preventDefault()
      this.isDragOver = false
    },
    
    handleDrop(e) {
      e.preventDefault()
      this.isDragOver = false
      
      const files = e.dataTransfer.files
      if (files.length > 0) {
        this.processFile(files[0])
      }
    },
    
    handleFileSelect(e) {
      const files = e.target.files
      if (files.length > 0) {
        this.processFile(files[0])
      }
    },
    
    processFile(file) {
      this.error = null
      
      // Validate file type
      if (!this.isValidAudioFile(file)) {
        this.error = 'Please select a valid audio file (MP3, WAV, M4A, FLAC, OGG, AAC)'
        return
      }
      
      // Validate file size
      if (file.size > this.maxFileSize) {
        this.error = `File size must be less than ${this.formatFileSize(this.maxFileSize)}`
        return
      }
      
      this.uploadedFile = file
      this.isUploaded = true
      this.$emit('file-selected', file)
    },
    
    isValidAudioFile(file) {
      const validTypes = [
        'audio/mpeg',
        'audio/wav',
        'audio/mp4',
        'audio/flac',
        'audio/ogg',
        'audio/aac',
        'audio/x-m4a'
      ]
      
      return validTypes.includes(file.type) || 
             file.name.match(/\.(mp3|wav|m4a|flac|ogg|aac)$/i)
    },
    
    formatFileSize(bytes) {
      if (!bytes) return '0 B'
      
      const sizes = ['B', 'KB', 'MB', 'GB']
      const i = Math.floor(Math.log(bytes) / Math.log(1024))
      return `${(bytes / Math.pow(1024, i)).toFixed(1)} ${sizes[i]}`
    },
    
    triggerFileInput() {
      if (!this.isUploaded) {
        this.$refs.fileInput.click()
      }
    },
    
    removeFile() {
      this.uploadedFile = null
      this.isUploaded = false
      this.error = null
      this.$refs.fileInput.value = ''
      this.$emit('file-removed')
    },
    
    uploadNewFile() {
      this.removeFile()
      this.$refs.fileInput.click()
    },
    
    setUploading(loading) {
      this.isUploading = loading
    }
  }
}
</script>

<style scoped>
.audio-uploader {
  width: 100%;
}

.upload-area {
  border: 2px dashed var(--gray-300);
  border-radius: var(--border-radius);
  padding: 3rem 2rem;
  text-align: center;
  cursor: pointer;
  transition: var(--transition);
  background: var(--white);
  position: relative;
}

.upload-area:hover {
  border-color: var(--primary-color);
  background: var(--gray-100);
}

.upload-area.drag-over {
  border-color: var(--primary-color);
  background: var(--gray-100);
  transform: scale(1.02);
}

.upload-area.uploading {
  border-color: var(--warning-color);
  background: #fff3cd;
}

.upload-area.uploaded {
  border-color: var(--success-color);
  background: #d4edda;
}

.file-input {
  position: absolute;
  opacity: 0;
  pointer-events: none;
}

.upload-content {
  pointer-events: none;
}

.upload-icon {
  font-size: 4rem;
  margin-bottom: 1rem;
}

.upload-icon .pulse {
  animation: pulse 1.5s infinite;
}

.upload-area h3 {
  margin-bottom: 0.5rem;
  color: var(--gray-800);
}

.upload-area p {
  color: var(--gray-600);
  margin-bottom: 1rem;
}

.file-info {
  font-weight: 500;
  color: var(--success-color) !important;
}

.supported-formats {
  margin-top: 1rem;
}

.supported-formats small {
  color: var(--gray-500);
}

.upload-actions {
  display: flex;
  gap: 1rem;
  justify-content: center;
  margin-top: 1rem;
}

@media (max-width: 768px) {
  .upload-area {
    padding: 2rem 1rem;
  }
  
  .upload-icon {
    font-size: 3rem;
  }
  
  .upload-actions {
    flex-direction: column;
    align-items: center;
  }
}
</style> 