# NS1 Temperature Sensor for Home Assistant

Home Assistant integration for the NS1 temperature sensor using the Mocreo v1 API.

## Features

- 🌡️ Real-time temperature monitoring from NS1 sensors
- 🔄 Automatic token refresh (refreshes at 80% of token lifetime)
- 🏠 Support for multiple homes and devices
- ⚙️ Easy setup through Home Assistant UI
- 🔐 Secure credential storage

## Installation

### HACS (Recommended)

1. Open HACS in Home Assistant
2. Click on "Integrations"
3. Click the three dots in the top right corner
4. Select "Custom repositories"
5. Add this repository URL and select "Integration" as the category
6. Click "Install"
7. Restart Home Assistant

### Manual Installation

1. Copy the `ns1_temperature` folder to your `custom_components` directory
2. Restart Home Assistant

## Configuration

1. Go to **Settings** → **Devices & Services**
2. Click **+ Add Integration**
3. Search for "NS1 Temperature Sensor"
4. Enter your Mocreo account email and password
5. Click **Submit**

Your NS1 temperature sensors will be automatically discovered and added as entities.

## Usage

Once configured, each NS1 sensor will appear as a temperature sensor entity in Home Assistant. You can:

- View current temperature in the UI
- Use in automations and scripts
- Create temperature-based triggers
- Display on dashboards

### Example Automation

```yaml
automation:
  - alias: "Alert on High Temperature"
    trigger:
      - platform: numeric_state
        entity_id: sensor.ns1_sensor_xxxxx_temperature
        above: 25
    action:
      - service: notify.mobile_app
        data:
          message: "Temperature is above 25°C!"
```

## API Details

This integration uses the Mocreo v1 API with the following endpoints:

- **Login**: Authenticates and obtains access/refresh tokens
- **Assets**: Retrieves list of homes
- **Devices**: Lists devices in each home
- **Device Details**: Gets temperature and other properties

### Token Management

- Access tokens are automatically refreshed at 80% of their lifetime
- Refresh tokens are used to obtain new access tokens
- Credentials are securely stored in Home Assistant

## Troubleshooting

### Authentication Failed

- Verify your email and password are correct
- Check that your Mocreo account is active

### Sensors Not Appearing

- Ensure your NS1 sensors are properly set up in the Mocreo app
- Check Home Assistant logs for error messages
- Try removing and re-adding the integration

### Enable Debug Logging

Add this to your `configuration.yaml`:

```yaml
logger:
  default: info
  logs:
    custom_components.ns1_temperature: debug
```

## Support

For issues, questions, or feature requests, please open an issue on GitHub.

## License

This integration is provided as-is. Mocreo and NS1 are trademarks of their respective owners.
