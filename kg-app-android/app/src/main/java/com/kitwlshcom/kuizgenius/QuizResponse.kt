package com.kitwlshcom.kuizgenius

import com.google.gson.annotations.SerializedName

/**
 * API 요청 시 서버로 보낼 데이터 형식
 */
data class QuizRequest(
    val keyword: String
)

/**
 * 서버에서 받아올 전체 퀴즈 데이터 구조
 */
data class QuizResponse(
    val keyword: String,
    @SerializedName("total_quizzes")
    val totalQuizzes: Int,
    val quizzes: List<QuizItem>,
    val philosophy: String
)

/**
 * 개별 퀴즈 항목의 데이터 구조
 */
data class QuizItem(
    val id: Int,
    val question: String,
    val options: List<String>,
    val answer: String,
    val explanation: String
)
