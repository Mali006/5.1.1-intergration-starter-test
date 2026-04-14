"""
Tests for ../app.py

Run from the project directory (not the tests directory) with the invocation `pytest tests/tests.py`
"""
import streamlit as st
from streamlit.testing.v1 import AppTest

def test_button_increments_counter():
    """Test that the counter increments when the button is clicked."""
    at = AppTest.from_file("app.py").run()

    # Initialize the session state.
    at.session_state.count = 1

    # Click the button
    at.button(key="increment").click().run()

    # Assert that the counter has been incremented
    assert at.session_state.count == 2

def test_button_decrements_counter():
    """Test that the counter decrements and respects the zero minimum."""
    at = AppTest.from_file("app.py").run()
    
    # 1. Test standard decrement
    at.session_state.count = 5
    at.button(key="decrement").click().run()
    assert at.session_state.count == 4

    # 2. Test zero floor boundary (should not go below 0)
    at.session_state.count = 0
    at.button(key="decrement").click().run()
    assert at.session_state.count == 0

def test_button_increments_counter_ten_x():
    """Test that the increment button adds 10 when 10x mode is active."""
    at = AppTest.from_file("app.py").run()

    # Enable 10x mode and initialize count
    at.checkbox(key="ten_x").check().run()
    at.session_state.count = 0
    
    at.button(key="increment").click().run()
    assert at.session_state.count == 10

def test_button_decrements_counter_ten_x():
    """Test that the decrement button subtracts 10 when 10x mode is active."""
    at = AppTest.from_file("app.py").run()

    # Enable 10x mode
    at.checkbox(key="ten_x").check().run()
    
    # 1. Test standard 10x decrement
    at.session_state.count = 25
    at.button(key="decrement").click().run()
    assert at.session_state.count == 15

    # 2. Test boundary: decrementing by 10 when current count is < 10
    at.session_state.count = 5
    at.button(key="decrement").click().run()
    assert at.session_state.count == 0

def test_output_text_correct():
    """Test that the text shows the correct value."""
    at = AppTest.from_file("app.py").run()

    # Initialize session state
    at.session_state.count = 0
    at.session_state.ten_x = False

    # Increment once at 1x, once at 10x.
    at.button(key="increment").click().run()
    at.checkbox(key="ten_x").check().run()
    at.button(key="increment").click().run()

    # Check text value (index 0 is the "Total count is..." string)
    assert at.markdown[0].value == "Total count is 11"