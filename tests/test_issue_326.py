import unittest
import unittest.mock
import os
import tempfile
import sys
from scripts import ecx_plugin

class TestFallbackMessages(unittest.TestCase):
    def test_fallback_messages_mention_boot_not_ecx_boot(self):
        messages = []
        def say(level, msg): messages.append(msg)
        
        # Test missing claude
        ecx_plugin.register(False, say)
        self.assertTrue(any("(/boot, not /ecx:boot)" in m for m in messages), messages)
        
        # Test plugin turned off
        messages = []
        with unittest.mock.patch("scripts.ecx_plugin.claude_bin", return_value="/fake/claude"), \
             unittest.mock.patch("scripts.ecx_plugin.installed", return_value={"ecx@ecx": False}):
            ecx_plugin.register(False, say)
            self.assertTrue(any("(/boot, not /ecx:boot" in m for m in messages), messages)
