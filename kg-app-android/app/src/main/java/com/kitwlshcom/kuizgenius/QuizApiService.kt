package com.kitwlshcom.kuizgenius

import okhttp3.OkHttpClient
import okhttp3.logging.HttpLoggingInterceptor
import retrofit2.Call
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import retrofit2.http.Body
import retrofit2.http.POST

interface QuizApiService {
    @POST("/api/generate-quiz")
    fun generateQuiz(@Body request: QuizRequest): Call<QuizResponse>

    companion object {
        // 서버 포트를 5001로 변경
        private const val BASE_URL = "http://10.0.2.2:5001"

        fun create(): QuizApiService {
            val logger = HttpLoggingInterceptor().apply {
                level = HttpLoggingInterceptor.Level.BODY
            }
            
            val client = OkHttpClient.Builder()
                .addInterceptor(logger)
                .build()

            val retrofit = Retrofit.Builder()
                .baseUrl("$BASE_URL/") 
                .client(client)
                .addConverterFactory(GsonConverterFactory.create())
                .build()

            return retrofit.create(QuizApiService::class.java)
        }
    }
}
