package com.kitwlshcom.kuizgenius

import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.TextView
import android.widget.Toast
import androidx.activity.enableEdgeToEdge
import androidx.appcompat.app.AppCompatActivity
import androidx.core.view.ViewCompat
import androidx.core.view.WindowInsetsCompat
import retrofit2.Call
import retrofit2.Callback
import retrofit2.Response

class MainActivity : AppCompatActivity() {

    private lateinit var etSearch: EditText
    private lateinit var btnGenerate: Button
    private lateinit var tvResult: TextView
    private val quizApiService = QuizApiService.create()

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_main)
        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }

        etSearch = findViewById(R.id.etSearch)
        btnGenerate = findViewById(R.id.btnGenerate)
        tvResult = findViewById(R.id.tvResult)

        btnGenerate.setOnClickListener {
            val keyword = etSearch.text.toString()
            if (keyword.isNotEmpty()) {
                fetchQuiz(keyword)
            } else {
                Toast.makeText(this, "검색어를 입력하세요", Toast.LENGTH_SHORT).show()
            }
        }
    }

    private fun fetchQuiz(keyword: String) {
        tvResult.text = "퀴즈 생성 중..."
        
        // 서버 가이드에 맞춰 QuizRequest 객체 전달
        val request = QuizRequest(keyword)
        
        quizApiService.generateQuiz(request).enqueue(object : Callback<QuizResponse> {
            override fun onResponse(call: Call<QuizResponse>, response: Response<QuizResponse>) {
                if (response.isSuccessful) {
                    val quizResponse = response.body()
                    if (quizResponse != null && quizResponse.quizzes.isNotEmpty()) {
                        // 첫 번째 퀴즈를 화면에 표시 (가이드에 따라 리스트 처리 가능)
                        val quiz = quizResponse.quizzes[0]
                        
                        val resultText = StringBuilder().apply {
                            append("키워드: ${quizResponse.keyword}\n")
                            append("철학: ${quizResponse.philosophy}\n\n")
                            append("질문 ${quiz.id}: ${quiz.question}\n\n")
                            append("보기:\n")
                            quiz.options.forEachIndexed { index, option ->
                                append("${index + 1}. $option\n")
                            }
                            append("\n정답: ${quiz.answer}\n")
                            append("해설: ${quiz.explanation}")
                        }.toString()
                        
                        tvResult.text = resultText
                    } else {
                        tvResult.text = "응답 데이터가 비어있습니다."
                    }
                } else {
                    tvResult.text = "서버 오류: ${response.code()}\n${response.errorBody()?.string()}"
                }
            }

            override fun onFailure(call: Call<QuizResponse>, t: Throwable) {
                tvResult.text = "통신 실패: ${t.message}"
            }
        })
    }
}
