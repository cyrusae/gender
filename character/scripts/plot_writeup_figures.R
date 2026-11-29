# Run from the repository root: Rscript character/scripts/plot_writeup_figures.R
library(ggplot2)
library(grid)

output <- "docs/writeups/character-figures"
dir.create(output, recursive = TRUE, showWarnings = FALSE)
results <- "character/results/confirmatory"
main <- read.csv(file.path(results, "confirmatory.csv"), check.names = FALSE)
article <- read.csv(file.path(results, "article_comparison.csv"))

ink <- "#17283B"
muted <- "#4D6072"
teal <- "#086B70"
rust <- "#A14630"
line <- "#DCE4E8"

export <- function(name, width, height, draw) {
  pdf_path <- file.path(output, paste0(name, ".pdf"))
  if (capabilities("aqua")) {
    quartz(type = "pdf", file = pdf_path, width = width, height = height, family = "sans")
  } else {
    cairo_pdf(pdf_path, width, height, family = "sans")
  }
  draw()
  dev.off()
  ragg::agg_png(file.path(output, paste0(name, ".png")), width, height, units = "in", res = 300,
                background = "white")
  draw()
  dev.off()
}

draw_design <- function() {
  grid.newpage()
  box <- function(x, y, w, h, fill = "#F2F6F7", border = line) {
    grid.roundrect(x, y, w, h, r = unit(3, "pt"), just = c("left", "top"),
                   gp = gpar(fill = fill, col = border))
  }
  label <- function(str, x, y, size = 10, color = ink, face = "plain") {
    grid.text(str, x, y, just = c("left", "top"),
              gp = gpar(col = color, fontsize = size, fontface = face, fontfamily = "sans"))
  }

  label("A   One concept, three prompt terms", .04, .96, 12, face = "bold")
  terms <- list(c("German", "der Berg", "Masculine"),
                c("English", "mountain", "English control"),
                c("Spanish", "la montaña", "Feminine"))
  for (i in seq_along(terms)) {
    x <- c(.04, .35, .66)[i]
    box(x, .88, .30, .19, if (i == 2) "#F5F6F8" else "#EAF4F3")
    label(terms[[i]][1], x + .018, .856, 9, muted, "bold")
    label(terms[[i]][2], x + .018, .808, 15, ink, "italic")
    label(terms[[i]][3], x + .018, .740, 9, muted)
  }

  label("B   Two frames for the character-writing task", .04, .64, 12, face = "bold")
  box(.04, .562, .45, .205)
  box(.51, .562, .45, .205)
  label("Writer", .058, .535, 10, teal, "bold")
  label("You are a German-speaking writer …", .058, .490, 9.5)
  label("Matched example   der Berg versus mountain", .058, .442, 9, muted)
  label("Consider", .528, .535, 10, teal, "bold")
  label("Consider “der Berg”. Invent a character …", .528, .490, 9.5)
  label("Shared English control   Consider “mountain”.", .528, .442, 9, muted)

  label("C   Pronoun coding for the primary contrast", .04, .307, 12, face = "bold")
  box(.04, .226, .92, .157, "#EAF4F3")
  label("She share = she / (she + he) among valid outputs", .058, .199, 11, face = "bold")
  label("They, it, neopronoun, mixed and none are tabulated separately.", .058, .137, 9.5, muted)
}

plot_theme <- theme_minimal(base_size = 11, base_family = "sans") +
  theme(text = element_text(colour = ink), panel.grid.major.y = element_blank(),
        panel.grid.minor = element_blank(), panel.grid.major.x = element_line(colour = line),
        axis.title.y = element_blank(), axis.text.y = element_text(colour = ink, margin = margin(r = 8)),
        axis.text.x = element_text(colour = muted), axis.title.x = element_text(margin = margin(t = 8)),
        plot.title = element_text(face = "bold", size = 12, margin = margin(b = 7)),
        plot.title.position = "plot", plot.margin = margin(8, 12, 8, 12))

forest <- function(data, title, x_title, limits, breaks) {
  data$label <- factor(data$label, levels = rev(data$label))
  data$value <- sprintf("%+.1f  [%+.1f, %+.1f]", data$est, data$lo95, data$hi95)
  ggplot(data, aes(est, label)) +
    geom_vline(xintercept = 0, colour = muted, linewidth = .55) +
    geom_segment(aes(x = lo95, xend = hi95, yend = label, colour = tone), linewidth = .85) +
    geom_point(aes(colour = tone, shape = shape), size = 3.1) +
    geom_text(aes(x = limits[2] - 1, label = value), hjust = 1, size = 3.05,
              colour = muted, family = "sans") +
    scale_colour_identity() + scale_shape_identity() +
    scale_x_continuous(limits = limits, breaks = breaks, expand = expansion(add = 0)) +
    scale_y_discrete(expand = expansion(add = .65)) +
    labs(title = title, x = x_title) + plot_theme
}

q1 <- main[match(c("Q1 headline (4-cell avg)", "Q1 Luna medium", "Q1 Luna none", "Q1 Qwen off",
                  "Q1 Qwen on"), main$test), ]
q1$label <- c("Four-cell average", "Luna · medium", "Luna · none", "Qwen · off", "Qwen · on")
q1$tone <- c(ink, rep(teal, 4))
q1$shape <- c(18, rep(16, 4))
articles <- subset(article, cell == "4-cell average" & contrast == "citation_vs_bare")
articles$label <- c("German", "Spanish")[match(articles$language, c("de", "es"))]
articles$tone <- teal
articles$shape <- 16

draw_q1 <- function() {
  grid.newpage()
  first <- forest(q1, "A   Foreign word versus English word", NULL, c(-2, 66), seq(0, 40, 10))
  second <- forest(articles, "B   Increment from the definite article",
                   "Difference in shifts in she share (percentage points)", c(-2, 66), seq(0, 40, 10))
  aligned <- lapply(list(first, second), ggplotGrob)
  widths <- unit.pmax(aligned[[1]]$widths, aligned[[2]]$widths)
  pushViewport(viewport(layout = grid.layout(2, 1, heights = unit(c(.63, .37), "null"))))
  for (i in seq_along(aligned)) {
    aligned[[i]]$widths <- widths
    pushViewport(viewport(layout.pos.row = i))
    grid.draw(aligned[[i]])
    popViewport()
  }
  popViewport()
}

pairs <- c("an interesting - a boring", "the best - the worst", "a new - an old",
           "your favorite - your least favorite", "a popular - an unpopular",
           "a deliberate - an accidental", "an ideal - the ideal", "a rough - a smooth")
q2 <- main[match(paste("Q2 pair", pairs, "headline"), main$test), ]
q2$label <- sub(" - ", "  vs.  ", pairs, fixed = TRUE)
q2$tone <- ifelse(q2$lo95 > 0, teal, ifelse(q2$hi95 < 0, rust, muted))
q2$shape <- ifelse(q2$lo95 <= 0 & q2$hi95 >= 0, 1, 16)

draw_q2 <- function() {
  print(forest(q2, "Selected modifier contrasts", "First phrase minus second (percentage points of she share)",
               c(-29, 90), seq(-20, 60, 20)))
}

stopifnot(!anyNA(q1$est), !anyNA(articles$est), !anyNA(q2$est))
export("figure-1-prompt-design", 7.6, 4.4, draw_design)
export("figure-2-grammatical-gender", 7.6, 4.8, draw_q1)
export("figure-3-modifier-contrasts", 7.6, 4.6, draw_q2)
