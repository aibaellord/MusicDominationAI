# Complete API Documentation

## Overview

Complete REST API documentation for AuroraMaximus Maximum Quality Processing.

---

## Base URL

```
https://api.auroramaximus.com
```

---

## Authentication

### API Key Authentication

Include API key in request headers:

```
Authorization: Bearer YOUR_API_KEY
```

---

## Endpoints

### Maximum Quality Processing

#### POST /maximum-quality/process

Process audio with all maximum quality enhancements.

**Request**:
- `audio_file` (file): Audio file to process
- `mode` (string): Processing mode ("fast", "balanced", "maximum")
- `enable_phases` (string, optional): Comma-separated list of phases to enable

**Response**:
```json
{
  "status": "success",
  "report": {
    "phases": {...},
    "metrics": {...}
  },
  "audio_url": "/download/processed.wav"
}
```

#### POST /maximum-quality/process-complete

Process audio through complete maximum quality pipeline.

**Request**:
- `audio_file` (file): Audio file to process
- `mode` (string): Processing mode

**Response**:
```json
{
  "status": "success",
  "report": {...},
  "quality_score": 0.95,
  "quality_level": "maximum"
}
```

#### GET /maximum-quality/capabilities

Get maximum quality enhancement capabilities.

**Response**:
```json
{
  "maximum_enhancements": {
    "total_enhancements": 23,
    "phases": {...},
    "modes": ["fast", "balanced", "maximum"]
  },
  "system_capabilities": {...}
}
```

#### POST /maximum-quality/analyze

Analyze audio quality without processing.

**Request**:
- `audio_file` (file): Audio file to analyze

**Response**:
```json
{
  "input_analysis": {...},
  "phase_coherence": {...},
  "temporal_coherence": {...}
}
```

---

### Analytics

#### GET /analytics/quality-trends

Get quality trends analysis.

**Query Parameters**:
- `window_size` (int, optional): Window size for trend analysis (default: 100)

**Response**:
```json
{
  "current_avg": 0.95,
  "historical_avg": 0.93,
  "trend": "improving",
  "volatility": 0.02
}
```

#### GET /analytics/quality-report

Generate comprehensive quality report.

**Query Parameters**:
- `output_path` (string, optional): Path to save report

**Response**:
```json
{
  "summary": {...},
  "phase_coherence": {...},
  "information_preservation": {...},
  "trends": {...}
}
```

#### GET /analytics/performance-summary

Get performance summary.

**Response**:
```json
{
  "total_processings": 1000,
  "avg_processing_time": 15.5,
  "p95_processing_time": 25.0,
  "avg_processing_speed": 3.87
}
```

#### GET /analytics/comprehensive-report

Get comprehensive monitoring report.

**Response**:
```json
{
  "performance": {...},
  "quality": {...},
  "errors": {...},
  "uptime_seconds": 86400
}
```

---

## Error Codes

- `400`: Bad Request - Invalid input
- `401`: Unauthorized - Missing or invalid API key
- `403`: Forbidden - Insufficient permissions
- `404`: Not Found - Resource not found
- `429`: Too Many Requests - Rate limit exceeded
- `500`: Internal Server Error - Server error
- `503`: Service Unavailable - Service temporarily unavailable

---

## Rate Limiting

- **Free Tier**: 100 requests/hour
- **Pro Tier**: 1000 requests/hour
- **Enterprise**: Unlimited

Rate limit headers:
- `X-RateLimit-Limit`: Request limit
- `X-RateLimit-Remaining`: Remaining requests
- `X-RateLimit-Reset`: Reset time (Unix timestamp)

---

## Examples

### Python

```python
import requests

# Process audio
with open('input.wav', 'rb') as f:
    files = {'audio_file': f}
    data = {'mode': 'maximum'}
    response = requests.post(
        'https://api.auroramaximus.com/maximum-quality/process-complete',
        files=files,
        data=data,
        headers={'Authorization': 'Bearer YOUR_API_KEY'}
    )
    result = response.json()
    print(f"Quality Score: {result['quality_score']}")
```

### cURL

```bash
curl -X POST "https://api.auroramaximus.com/maximum-quality/process-complete" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -F "audio_file=@input.wav" \
  -F "mode=maximum"
```

---

*Complete API documentation with all endpoints, parameters, and examples.*








