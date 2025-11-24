# AuroraMaximus API Reference

## Base URL
```
http://localhost:8000
```

## Authentication
Currently, the API does not require authentication. Rate limiting is applied per IP address.

## Rate Limits
- **Upload endpoint**: 50 requests per minute per IP
- **Other endpoints**: 100 requests per minute per IP

## Endpoints

### Health Check
```http
GET /health
```

Returns service health status.

**Response:**
```json
{
  "status": "healthy",
  "service": "AuroraMaximus API",
  "timestamp": "2024-01-01T00:00:00",
  "version": "1.0.0"
}
```

### Upload Audio File
```http
POST /ingest
```

Upload and ingest an audio file for processing.

**Request:**
- `file` (multipart/form-data): Audio file (WAV, FLAC, MP3)
- `project_id` (optional): Project identifier

**Response:**
```json
{
  "take_id": "uuid",
  "filename": "uuid.wav",
  "status": "queued",
  "message": "File uploaded successfully and queued for processing"
}
```

### Get Take Information
```http
GET /takes/{take_id}
```

Get information about a processed take.

**Response:**
```json
{
  "take_id": "uuid",
  "filename": "audio.wav",
  "status": "processed",
  "quality_score": 0.85,
  "emotion_vector": [0.6, 0.7, 0.5, 0.8],
  "duration": 180.5,
  "sample_rate": 44100
}
```

### Start Optimization
```http
POST /optimize
```

Start an optimization job for multiple takes.

**Request:**
```json
{
  "project_id": "project_uuid",
  "take_ids": ["take1", "take2"],
  "target_emotion": [0.6, 0.7, 0.5, 0.8],
  "max_iterations": 250,
  "parallel_workers": 8
}
```

**Response:**
```json
{
  "job_id": "job_uuid",
  "status": "queued",
  "estimated_duration_seconds": 125.0
}
```

### Get Job Status
```http
GET /jobs/{job_id}
```

Get status and results of a processing job.

**Response:**
```json
{
  "job_id": "job_uuid",
  "status": "completed",
  "result": {
    "config": {...},
    "score": 0.92,
    "trace": [...]
  }
}
```

### Start Mastering
```http
POST /master
```

Start a mastering job.

**Request:**
```json
{
  "project_id": "project_uuid",
  "optimized_audio_path": "/path/to/audio.wav",
  "target_format": "wav",
  "target_lufs": -14.0,
  "device_profile": "spotify"
}
```

### Batch Inference
```http
POST /infer
```

Perform batch inference on multiple takes.

**Request:**
```json
{
  "take_ids": ["take1", "take2"]
}
```

**Response:**
```json
{
  "items": [
    {
      "take_id": "take1",
      "quality": 0.85,
      "emotion": [0.6, 0.7, 0.5, 0.8],
      "lufs": -14.2
    }
  ]
}
```

### Download Processed Audio
```http
GET /takes/{take_id}/download?format=wav
```

Download processed audio file (presigned URL if MinIO available).

## Error Responses

All errors follow this format:
```json
{
  "detail": "Error message"
}
```

**Status Codes:**
- `400`: Bad Request (invalid input)
- `404`: Not Found
- `429`: Rate Limit Exceeded
- `500`: Internal Server Error

## Device Profiles

Available device profiles:
- `spotify`: Spotify playback optimization (-14.0 LUFS)
- `youtube`: YouTube playback optimization (-14.0 LUFS)
- `apple_music`: Apple Music playback optimization (-16.0 LUFS)
- `iphone`: iPhone speaker optimization (-14.0 LUFS)
- `car_stereo`: Car stereo optimization (-12.0 LUFS)
- `club_system`: Club sound system (-6.0 LUFS)
- `vinyl`: Vinyl mastering (-12.0 LUFS)
- `cd`: CD mastering (-14.0 LUFS)
- `tiktok`: TikTok optimization (-16.0 LUFS)
- `instagram`: Instagram optimization (-14.0 LUFS)
- `soundcloud`: SoundCloud optimization (-14.0 LUFS)
- `podcast`: Podcast optimization (-19.0 LUFS)
- `audiobook`: Audiobook optimization (-23.0 LUFS)
- `gaming`: Gaming optimization (-12.0 LUFS)

## Emotion Vector

The emotion vector is a 4-dimensional vector:
- `[0]`: Valence (negative to positive emotion)
- `[1]`: Arousal (calm to excited)
- `[2]`: Tension (relaxed to tense)
- `[3]`: Clarity (muddy to clear)

All values are in the range [0.0, 1.0].

