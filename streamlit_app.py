#!/usr/bin/env python3
"""
Simple Streamlit UI for Binance Futures Trading Bot
Clean and minimal interface for placing orders
"""

import streamlit as st
import json
from trading_bot import BasicBot
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Trading Bot UI",
    page_icon="📈",
    layout="centered"
)

# Initialize session state
if 'bot' not in st.session_state:
    st.session_state.bot = None

def init_bot():
    """Initialize trading bot"""
    try:
        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        
        if not api_key or not api_secret:
            st.error("Please set BINANCE_API_KEY and BINANCE_API_SECRET in .env file")
            return False
        
        st.session_state.bot = BasicBot(api_key, api_secret, testnet=True)
        return True
    except Exception as e:
        st.error(f"Failed to initialize bot: {str(e)}")
        return False

def main():
    st.title("📈 Binance Futures Trading Bot")
    st.markdown("---")
    
    # Initialize bot
    if st.session_state.bot is None:
        if not init_bot():
            st.stop()
    
    # Test connectivity section
    st.subheader("🔗 Connection Test")
    
    if st.button("Test Connection"):
        with st.spinner("Testing connection..."):
            try:
                result = st.session_state.bot.test_connectivity()
                st.success("✅ Connected successfully!")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Available Symbols", result["symbols"])
                with col2:
                    active_balance = [b for b in result["balance"] if float(b["balance"]) > 0]
                    st.metric("Active Balances", len(active_balance))
                
                with st.expander("View Account Balance"):
                    st.json(result["balance"])
                    
            except Exception as e:
                st.error(f"❌ Connection failed: {str(e)}")
    
    st.markdown("---")
    
    # Trading section
    st.subheader("💹 Place Order")
    
    # Order form
    col1, col2 = st.columns(2)
    
    with col1:
        symbol = st.selectbox(
            "Trading Pair",
            ["BTCUSDT", "ETHUSDT", "BNBUSDT", "ADAUSDT", "SOLUSDT"]
        )
        
        side = st.selectbox("Order Side", ["BUY", "SELL"])
        
    with col2:
        order_type = st.selectbox("Order Type", ["MARKET", "LIMIT"])
        
        quantity = st.number_input(
            "Quantity", 
            min_value=0.001, 
            step=0.001, 
            format="%.6f"
        )
    
    # Price input for limit orders
    price = None
    if order_type == "LIMIT":
        price = st.number_input(
            "Price", 
            min_value=0.01, 
            step=0.01, 
            format="%.2f"
        )
    
    # Place order button
    if st.button("🚀 Place Order", type="primary"):
        if quantity <= 0:
            st.error("Please enter a valid quantity")
        elif order_type == "LIMIT" and (not price or price <= 0):
            st.error("Please enter a valid price for limit orders")
        else:
            with st.spinner(f"Placing {order_type} {side} order..."):
                try:
                    if order_type == "MARKET":
                        result = st.session_state.bot.place_market_order(symbol, side, quantity)
                    else:
                        result = st.session_state.bot.place_limit_order(symbol, side, quantity, price)
                    
                    st.success("✅ Order placed successfully!")
                    
                    # Display order details
                    st.subheader("📋 Order Details")
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Order ID", result.get('orderId'))
                    with col2:
                        st.metric("Status", result.get('status'))
                    with col3:
                        st.metric("Executed Qty", result.get('executedQty', 0))
                    
                    # Show full response
                    with st.expander("View Full Response"):
                        st.json(result)
                        
                except Exception as e:
                    st.error(f"❌ Order failed: {str(e)}")
    
    st.markdown("---")
    st.caption("⚠️ This bot operates on Binance Testnet - No real money involved")

if __name__ == "__main__":
    main()