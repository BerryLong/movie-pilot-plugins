from app.plugins import _PluginBase
from typing import List, Dict, Any, Tuple
import os
from datetime import datetime

class IdentifyUnseeded(_PluginBase):
    plugin_id = "identifyunseeded"
    plugin_name = "未做种文件识别"
    plugin_desc = "扫描本地媒体库，识别出那些下载后已删除任务、不在做种中的文件"
    plugin_version = "1.0.0"
    plugin_author = "YourName"
    plugin_icon = "🔍"
    
    _enabled = False
    _downloader_host = ""
    _downloader_port = 8080
    _downloader_type = "qbittorrent"
    _media_paths = []
    _scan_results = []
    
    def init_plugin(self, config: dict = None):
        if config:
            self._enabled = config.get("enabled", False)
            self._downloader_host = config.get("downloader_host", "")
            self._downloader_port = config.get("downloader_port", 8080)
            self._downloader_type = config.get("downloader_type", "qbittorrent")
            media_paths_str = config.get("media_paths", "")
            self._media_paths = [p.strip() for p in media_paths_str.split("\n") if p.strip()]
            self.update_config(config)
        print(f"[IdentifyUnseeded] 初始化完成, 启用: {self._enabled}")
    
    def get_state(self) -> bool:
        return self._enabled
    
    def get_form(self) -> Tuple[List[dict], Dict[str, Any]]:
        return [
            {
                "component": "VSwitch",
                "props": {
                    "label": "启用插件",
                    "model": "enabled"
                }
            },
            {
                "component": "VSelect",
                "props": {
                    "label": "下载器类型",
                    "model": "downloader_type",
                    "items": [
                        {"title": "qBittorrent", "value": "qbittorrent"},
                        {"title": "Transmission", "value": "transmission"}
                    ]
                }
            },
            {
                "component": "VTextField",
                "props": {
                    "label": "下载器地址",
                    "model": "downloader_host",
                    "placeholder": "localhost"
                }
            },
            {
                "component": "VTextField",
                "props": {
                    "label": "下载器端口",
                    "model": "downloader_port",
                    "placeholder": "8080"
                }
            },
            {
                "component": "VTextarea",
                "props": {
                    "label": "媒体库路径（每行一个）",
                    "model": "media_paths",
                    "rows": 3,
                    "placeholder": "/downloads/complete\n/media/movies"
                }
            },
            {
                "component": "VBtn",
                "props": {
                    "color": "primary",
                    "variant": "tonal",
                    "onclick": "executeScan"
                },
                "children": [
                    {"component": "VIcon", "props": {"icon": "mdi-magnify"}},
                    "开始扫描"
                ]
            }
        ], {
            "enabled": False,
            "downloader_type": "qbittorrent",
            "downloader_host": "localhost",
            "downloader_port": 8080,
            "media_paths": ""
        }
    
    def get_page(self) -> List[dict]:
        return [
            {
                "component": "VCard",
                "props": {"title": "未做种文件列表"},
                "children": [
                    {
                        "component": "VCardText",
                        "children": [
                            {
                                "component": "VDataTable",
                                "props": {
                                    "headers": [
                                        {"title": "文件路径", "key": "path"},
                                        {"title": "文件大小", "key": "size"},
                                        {"title": "修改时间", "key": "mtime"}
                                    ],
                                    "items": "scan_results"
                                }
                            }
                        ]
                    }
                ]
            }
        ]
    
    def get_api(self) -> List[Dict[str, Any]]:
        return [
            {
                "path": "/scan",
                "method": "post",
                "summary": "执行扫描",
                "endpoint": self._api_scan
            }
        ]
    
    async def _api_scan(self) -> dict:
        try:
            # 模拟扫描结果
            self._scan_results = [
                {
                    "path": "/test/file1.mkv",
                    "size": "1.2 GB",
                    "mtime": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
            ]
            self.update_page_data({"scan_results": self._scan_results})
            return {"success": True, "message": f"扫描完成，发现 {len(self._scan_results)} 个文件"}
        except Exception as e:
            return {"success": False, "message": str(e)}
    
    def stop_service(self):
        self._enabled = False
        print("[IdentifyUnseeded] 插件已停止")