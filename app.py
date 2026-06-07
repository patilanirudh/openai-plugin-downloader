import os
import requests
import logging
from flask import Flask, request, jsonify

log = logging.getLogger(__name__)
logging.basicConfig(level=os.environ.get('LOG_LEVEL', 'WARNING'), stream=sys.stderr)

def fetch(url: str, timeout: int = 10) -> dict:
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        log.error(f"Request failed: {e}")
        raise

def get_plugins() -> list:
    url = "https://api.github.com/repos/openai/plugins/tags"
    try:
        response = fetch(url, timeout=10)
        return response["tags"]
    except requests.RequestException as e:
        log.error(f"Failed to retrieve plugins: {e}")
        raise

def download_plugin(plugin_tag: str) -> None:
    url = f"https://api.github.com/repos/openai/plugins/{plugin_tag}/zipball/{plugin_tag}"
    try:
        response = fetch(url, timeout=10)
        with open(plugin_tag + ".zip", "wb") as file:
            file.write(response.content)
        log.info(f"Downloaded plugin {plugin_tag}")
    except requests.RequestException as e:
        log.error(f"Failed to download plugin {plugin_tag}: {e}")

def main() -> int:
    plugins = get_plugins()
    if not plugins:
        log.warning("No plugins found")
        return 1
    for plugin in plugins:
        try:
            download_plugin(plugin)
        except Exception as e:
            log.error(f"Failed to download plugin {plugin}: {e}")
            return 1
    return 0

def create_app() -> Flask:
    app = Flask(__name__)
    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok"})
    @app.errorhandler(404)
    def page_not_found(e):
        return jsonify({"error": "Not Found"}), 404
    @app.errorhandler(500)
    def internal_server_error(e):
        return jsonify({"error": "Internal Server Error"}), 500
    app.run(host=os.environ.get("HOST", "0.0.0.0"), port=int(os.environ.get("PORT", "8080")), debug=os.environ.get('FLASK_DEBUG','false')=='true')
    return app

if __name__ == '__main__':
    sys.exit(main())