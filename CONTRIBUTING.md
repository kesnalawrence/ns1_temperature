# Contributing to NS1 Temperature Sensor Integration

Thanks for your interest in contributing! 

## How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- A clear description of the problem
- Steps to reproduce
- Your Home Assistant version
- Relevant log entries (with debug logging enabled)

### Suggesting Features

Feature requests are welcome! Please open an issue describing:
- The feature you'd like to see
- Why it would be useful
- Any implementation ideas you have

### Pull Requests

1. Fork the repository
2. Create a new branch for your feature (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Test thoroughly with Home Assistant
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to your branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines
- Use type hints
- Add docstrings to functions and classes
- Keep commits focused and atomic

### Testing

Before submitting:
- Test with your actual NS1 sensors
- Check logs for errors
- Verify token refresh works correctly
- Test setup/config flow in the UI

## Development Setup

1. Clone the repository
2. Copy to your Home Assistant `custom_components` folder
3. Restart Home Assistant
4. Enable debug logging in `configuration.yaml`:

```yaml
logger:
  default: info
  logs:
    custom_components.ns1_temperature: debug
```

## Questions?

Feel free to open an issue for questions or join the discussion!
