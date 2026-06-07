# openai-plugin-downloader
A command-line tool to download plugins from the OpenAI plugins GitHub repository for offline use.

## Overview
The openai-plugin-downloader is a CLI application that retrieves and downloads plugins from the OpenAI plugins GitHub repository. This project is designed for users who want to access and utilize the plugins offline, without relying on an active internet connection.

## Prerequisites
- Python 3.8 or higher

## Installation
```bash
git clone https://github.com/your-username/openai-plugin-downloader.git
cd openai-plugin-downloader
pip install -r requirements.txt
```

## Configuration
The following environment variables are required for the application to function correctly:

| Environment Variable | Description | Example Value |
| --- | --- | --- |
| OPENAI_API_KEY | Your OpenAI API key. You can obtain one from [OpenAI's website](https://openai.com/api/). | `ghp_1234567890abcdef` |

## Usage
To download a plugin, use the following command:
```bash
python -m openai_plugin_downloader --tag <plugin-tag>
```
Replace `<plugin-tag>` with the actual tag of the plugin you want to download.

Example usage:
```bash
python -m openai_plugin_downloader --tag latest
```
This will download the latest version of the plugin.

## License
The MIT License (MIT)