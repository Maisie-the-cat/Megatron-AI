"""
간단한 로그 관리 UI 컴포넌트 - 간소화된 버전
"""

import streamlit as st
from datetime import datetime
from typing import Dict, Any, List

from src.utils.logging.minimal_logger import get_minimal_logger

class SimpleLogManagerUI:
    """간단한 로그 관리 UI 클래스 - 재현 기능에 집중"""
    
    def __init__(self):
        self.logger = get_minimal_logger()
        
    def display_simple_log_page(self):
        """간단한 로그 페이지 표시"""
        st.title("📊 :red[Session Logs]")
        
        # 뒤로가기 버튼
        col1, col2 = st.columns([1, 4])
        with col1:
            if st.button("← Back", use_container_width=True):
                st.session_state.app_stage = "main_app"
                st.rerun()
        
        st.divider()
        
        # 세션 목록 로드
        all_sessions = self.logger.list_sessions()
        sessions = all_sessions[:20]  # 최근 20개만 표시
        
        if not sessions:
            st.info("No sessions found")
            return
        
        # 세션 목록 표시
        st.subheader("📋 Recent Sessions")
        st.caption(f"Showing {len(sessions)} most recent sessions")
        
        for session in sessions:
            self._display_session_card(session)
    
    def _display_session_card(self, session: Dict[str, Any]):
        """세션 카드 표시"""
        with st.container():
            # 세션 헤더
            col1, col2, col3 = st.columns([3, 1, 1])
            
            with col1:
                # 시간 포맷팅
                try:
                    dt = datetime.fromisoformat(session['start_time'].replace('Z', '+00:00'))
                    time_str = dt.strftime("%Y-%m-%d %H:%M:%S")
                except:
                    time_str = session['start_time'][:19]
                
                st.markdown(f"**🕒 {time_str}**")
                st.caption(f"Session: {session['session_id'][:16]}...")
                
                # 내용 미리보기 (첫 번째 사용자 입력 찾기)
                preview_text = session.get('preview', "No user input found")
                st.caption(f"💬 {preview_text}")
            
            with col2:
                st.metric("Events", session.get('event_count', 0))
            
            with col3:
                # Replay 버튼 (가장 중요한 기능)
                if st.button("🎬 Replay", key=f"replay_{session['session_id']}", use_container_width=True):
                    self._start_replay(session['session_id'])
            
            st.divider()
    
    def _start_replay(self, session_id: str):
        """세션 재생 시작 - 메인 앱으로 이동"""
        try:
            # 재생할 세션 ID를 세션 상태에 저장
            st.session_state.replay_session_id = session_id
            st.session_state.replay_mode = True
            
            # 메인 앱으로 이동
            st.session_state.app_stage = "main_app"
            st.success(f"Starting replay for session {session_id[:16]}...")
            st.rerun()
            
        except Exception as e:
            st.error(f"Failed to start replay: {e}")
