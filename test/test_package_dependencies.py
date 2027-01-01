from pathlib import Path
from xml.etree import ElementTree


def test_bringup_launch_runtime_dependencies_are_declared():
    root = ElementTree.parse(Path(__file__).parents[1] / "package.xml").getroot()
    declared = {
        dep.text
        for dep in root.findall("exec_depend")
        if dep.text
    }

    assert {"launch", "launch_ros", "lifecycle_msgs"} <= declared
