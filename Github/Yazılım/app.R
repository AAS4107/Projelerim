library(shiny)
library(ggplot2)

ui <- fluidPage(
  titlePanel("Grafikli İki Sayı Hesap Makinesi"),
  
  sidebarLayout(
    sidebarPanel(
      # Sayı Girdileri
      numericInput("num1", "1. Sayı (X):", value = 10),
      numericInput("num2", "2. Sayı (Y) [Opsiyonel]:", value = 5),
      
      hr(),
      h4("İşlem Seçin:"),
      
      # Temel İşlem Butonları
      fluidRow(
        column(3, actionButton("btn_add", "+", class = "btn-primary btn-block")),
        column(3, actionButton("btn_sub", "-", class = "btn-primary btn-block")),
        column(3, actionButton("btn_mul", "×", class = "btn-primary btn-block")),
        column(3, actionButton("btn_div", "÷", class = "btn-primary btn-block"))
      ),
      br(),
      # Üs / Kök Butonları
      fluidRow(
        column(6, actionButton("btn_sq", "X² (Kare)", class = "btn-info btn-block")),
        column(6, actionButton("btn_sqrt", "√X (Karekök)", class = "btn-info btn-block"))
      ),
      br(),
      # Trigonometri Butonları
      fluidRow(
        column(4, actionButton("btn_sin", "sin(X)", class = "btn-warning btn-block")),
        column(4, actionButton("btn_cos", "cos(X)", class = "btn-warning btn-block")),
        column(4, actionButton("btn_tan", "tan(X)", class = "btn-warning btn-block"))
      ),
      
      hr(),
      h3("Sonuç:"),
      verbatimTextOutput("calc_result")
    ),
    
    mainPanel(
      h4("İşlemin Görsel Grafiği"),
      plotOutput("calc_plot", height = "450px")
    )
  )
)

server <- function(input, output, session) {
  
  # Aktif durumu tutan reaktif değer
  state <- reactiveValues(
    op_name = "Toplama",
    val1 = 10,
    val2 = 5,
    result = 15,
    type = "binary" # 'binary' (iki sayıyla) veya 'unary' (tek sayıyla)
  )
  
  # Buton Dinleyicileri
  observeEvent(input$btn_add, {
    state$op_name <- "Toplama (+)"
    state$val1 <- input$num1; state$val2 <- input$num2
    state$result <- input$num1 + input$num2
    state$type <- "binary"
  })
  
  observeEvent(input$btn_sub, {
    state$op_name <- "Çıkarma (-)"
    state$val1 <- input$num1; state$val2 <- input$num2
    state$result <- input$num1 - input$num2
    state$type <- "binary"
  })
  
  observeEvent(input$btn_mul, {
    state$op_name <- "Çarpma (×)"
    state$val1 <- input$num1; state$val2 <- input$num2
    state$result <- input$num1 * input$num2
    state$type <- "binary"
  })
  
  observeEvent(input$btn_div, {
    state$op_name <- "Bölme (÷)"
    state$val1 <- input$num1; state$val2 <- input$num2
    state$result <- if(input$num2 != 0) input$num1 / input$num2 else NA
    state$type <- "binary"
  })
  
  observeEvent(input$btn_sq, {
    state$op_name <- "Kare Alarak (X²)"
    state$val1 <- input$num1
    state$result <- input$num1 ^ 2
    state$type <- "unary"
  })
  
  observeEvent(input$btn_sqrt, {
    state$op_name <- "Karekök (√X)"
    state$val1 <- input$num1
    state$result <- if(input$num1 >= 0) sqrt(input$num1) else NA
    state$type <- "unary"
  })
  
  # Trigonometrik işlemler (Açı radyan cinsinden alınır, dereceye çevrilir)
  observeEvent(input$btn_sin, {
    state$op_name <- "Sinüs sin(X°)"
    state$val1 <- input$num1
    state$result <- sin(input$num1 * pi / 180)
    state$type <- "unary"
  })
  
  observeEvent(input$btn_cos, {
    state$op_name <- "Kosinüs cos(X°)"
    state$val1 <- input$num1
    state$result <- cos(input$num1 * pi / 180)
    state$type <- "unary"
  })
  
  observeEvent(input$btn_tan, {
    state$op_name <- "Tanjant tan(X°)"
    state$val1 <- input$num1
    state$result <- tan(input$num1 * pi / 180)
    state$type <- "unary"
  })

  # Metin Metin Sonucu
  output$calc_result <- renderText({
    if (is.na(state$result)) {
      "Tanımsız / Hatalı İşlem!"
    } else {
      paste(state$result)
    }
  })
  
  # Görsel Grafik Görünümü
  output$calc_plot <- renderPlot({
    if (is.na(state$result)) {
      plot(1, type="n", axes=FALSE, xlab="", ylab="")
      text(1, 1, "Tanımsız İşlem (Sıfıra Bölme veya Negatif Kök)", col="red", cex=1.5)
      return()
    }
    
    if (state$type == "binary") {
      # İki girdili işlemler için sütun grafiği karşılaştırması
      df <- data.frame(
        Eleman = factor(c("1. Sayı (X)", "2. Sayı (Y)", "SONUÇ"), 
                        levels = c("1. Sayı (X)", "2. Sayı (Y)", "SONUÇ")),
        Değer = c(state$val1, state$val2, state$result)
      )
      
      ggplot(df, aes(x = Eleman, y = Değer, fill = Eleman)) +
        geom_col(width = 0.5, show.legend = FALSE) +
        geom_text(aes(label = round(Değer, 4)), vjust = -0.5, size = 6) +
        scale_fill_manual(values = c("#2b5c8f", "#4682B4", "#2E8B57")) +
        theme_minimal(base_size = 16) +
        labs(title = paste("İşlem:", state$op_name), y = "Miktar", x = "")
      
    } else {
      # Tek girdili işlemler (Kare, Kök, Sin, Cos, Tan) için girdi-çıktı değişimi
      df <- data.frame(
        Aşama = factor(c("Girdi (X)", "Çıktı (Sonuç)"), levels = c("Girdi (X)", "Çıktı (Sonuç)")),
        Değer = c(state$val1, state$result)
      )
      
      ggplot(df, aes(x = Aşama, y = Değer, fill = Aşama)) +
        geom_col(width = 0.4, show.legend = FALSE) +
        geom_text(aes(label = round(Değer, 4)), vjust = -0.5, size = 6) +
        scale_fill_manual(values = c("#D9534F", "#5CB85C")) +
        theme_minimal(base_size = 16) +
        labs(title = paste("İşlem:", state$op_name), y = "Miktar", x = "")
    }
  })
}

shinyApp(ui = ui, server = server)