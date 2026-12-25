
var calendar; // 사이즈 조정 떄문에 전역변수로 뺌
const COLORS = [
	'#64b5f6', // 파랑
	'#81c784', // 녹색 
	'#e57373', // 빨강 
	'#ba68c8', // 보라
	'#f06292', // 분홍 
	'#7986cb', // 파랑보라
	'#4db6ac', // 민트
	'#9575cd', // 연보라
	'#ff9800', // 오렌지
	'#4dd0e1', // 청록
	'#7cb342', // 올리브그린
	'#009688', // 청록
	'#8d6e63', // 브라운
	'#a1887f', // 그레이브라운
	'#fbc02d'  // 머스타드
];

function setSchoolScheduleCalendar(params) {
	var fromYmd	 = params.aaFromYmd;
	var toYmd	 = params.aaToYmd;
	var data	 = params.res;
	var baseDt = dateFormat(new Date(), "");
	var events = [];
	
	if( data != null && !$.isEmptyObject( data ) && !$.isEmptyObject( data.SchoolSchedule ) ) {
		var listTotalCount = data.SchoolSchedule[0].head[0].list_total_count;
		var result = data.SchoolSchedule[0].head[1].RESULT;
		
		if( listTotalCount > 0 && result.CODE == "INFO-000") {
			const rows = data.SchoolSchedule[1].row;
			events = getScheduleCalendarEvents(rows);
		}
	}
	
	var calendarEl = document.getElementById('schedule_calendar');
	
    calendar = new FullCalendar.Calendar(calendarEl, {
			initialView: window.innerWidth < 768 ? 'listMonth' : 'dayGridMonth',
			headerToolbar: {
					        left: 'prev,next',
					        center: 'title',
							right: 'today'
					      },
			initialDate: baseDt,
			allDayText: '',
			editable: false,
			selectable: true,
			businessHours: true,
			dayMaxEvents: false,
			fixedWeekCount: false,
			locale: 'ko',
			dayCellContent: function (info) {
				var number = document.createElement("a");
				number.classList.add("fc-daygrid-day-number");
				number.innerHTML = info.dayNumberText.replace("일", "").replace("日", "");
				return {html : number.outerHTML};
			},
			eventDidMount(info) {
				const title = info.event.title || '';
				const index = getColorIndex(title);
				const color = COLORS[index];
				
				const dot = info.el.querySelector('.fc-daygrid-event-dot') || info.el.querySelector('.fc-list-event-dot');
				if (dot) {
					dot.style.borderColor = color;
					dot.style.backgroundColor = color;
				} else {
					info.el.style.backgroundColor = color;
					info.el.style.borderColor = color;
				}
			}
  	});

	if(events.length > 0) {
		calendar.addEventSource(events);
		calendar.render();
		$('table.fc-scrollgrid').prepend(
			'<caption>학사일정 캘린더</caption>'
		)
		$('table.fc-scrollgrid').attr('role', 'table');
	}else {
		$('#calendar_schedule').hide();
	}
	
	var month_int = calendar.getDate().getYear() * 12 + calendar.getDate().getMonth();
		
	$('.fc-next-button').click(function (e) {
		$('.fc-prev-button').attr('disabled', false);
		var curr_month_int = calendar.getDate().getYear() * 12 + calendar.getDate().getMonth();
		if(curr_month_int - month_int == 1) {
			$('.fc-next-button').attr('disabled', true);
		}
	});
	
	$('.fc-prev-button').click(function (e) {
		$('.fc-next-button').attr('disabled', false);
		var curr_month_int = calendar.getDate().getYear() * 12 + calendar.getDate().getMonth();
		if(month_int - curr_month_int == 1) {
			$('.fc-prev-button').attr('disabled', true);
		}
	});
}

function getScheduleCalendarEvents(rows) {
	const events = [];
	const runs = new Map();
	
	const flush = (title, run) => {
				if (!run || !run.start) return;
				if (run.end !== run.start) {
					// 여러 날 연속: end는 마지막날의 다음날
					events.push({
						title: title,
						start: run.start,
						end: getNextDay(run.end)
					})
				} else{
					// 단일 날짜: start 만
					events.push({
						display: 'list-item',
						title: title,
						start: run.start
					})
				}
			}
			
	for (const r of rows) {
		const title = (r.EVENT_NM || '').trim();
		const ymd = (r.AA_YMD || '').trim();
		if (!title || !ymd) continue;
		
		const run = runs.get(title)
		if (!run) {
			// 새구간 시작
			runs.set(title, { start: ymd, end: ymd });
		} else if(ymd <= run.end ) {
			// 같은 이름의 같은 기간의 일정 중복표시 안함
			continue;
		} else if(getNextDay(run.end) === ymd) {
			// 바로 다음날 -> 구간 연장
			run.end = ymd;
		} else {
			// 불연속 -> 기존 구간 이벤트 확정 후, 새 구간 시작
			flush(title, run);
			runs.set(title, { start : ymd, end: ymd });
		}
		
	}
	// 남은 구간 모두 flush
	for (const [title, run] of runs.entries()) {
		flush(title, run);	
	}
	return events;
}

var colorMap = new Map(); 
var colorIndex = 0;

function getColorIndex(str) {
	let index = colorMap.get(str);
	
	if(index != 0 && !index) {
		if(colorIndex == COLORS.length) colorIndex = 0;
		index = colorIndex++;
		colorMap.set(str, index);
	}
	return index;
}
