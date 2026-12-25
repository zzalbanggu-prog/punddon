﻿/**
 * 급식정보 나이스 교육정보 개방 포털 OPEN API 호출 함수
 * @param: schulCode(String): neis 학교코드
 * @param: aptpOfcdcScCode(String): 시도교육청 코드
 * @param: sdSchulCode(String): 표준학교코드
 * @param: startDt(int): 시작일자(오늘날짜 - startDt)
 * @param: endDt(int): 종료일자(오늘날짜 + endDt)
 * @param: wrapper(Element): 화면 구성시 감싸는 div객체
 * @note: requestApiMealInfo("T10", "9296071", 0, 7, "setMealInfoUi");
 */
function requestApiMealInfo(schulCode, atptOfcdcScCode, sdSchulCode, callback) {
	var startDt = 7;
	var endDt = 7;
	
	var formDt = new Date();
	var toDt = new Date();
	formDt.setDate( formDt.getDate() - startDt );
	toDt.setDate( toDt.getDate() + endDt );
	var mlsvFromYmd = dateFormat(formDt, "");
	var mlsvToYmd = dateFormat(toDt, "");
	
	// api 요청
	var params = {    sdSchulCode : sdSchulCode
					, atptOfcdcScCode : atptOfcdcScCode
					, mlsvFromYmd : mlsvFromYmd
					, mlsvToYmd : mlsvToYmd
				}
	var contextPath = window.location.origin;
	var neisUrl;
	
	$.ajax({
		type : 'post',
		url : contextPath + "/getMealInfoApiUrl.do",
		data : params,
		async: false,
		success:function (data) {
			neisUrl = data;
		}
	})	
	
	$.get(neisUrl, function(res) {
		if( res != null && !$.isEmptyObject(res) ) {
			var result;
			if(typeof res == 'string'){
				result = JSON.parse(res)
			}else{
				result = res;
			}
			var obj = {
				schulCode : schulCode
				, mlsvFromYmd : mlsvFromYmd
				, mlsvToYmd : mlsvToYmd
				, res : result
			}
			callbackFunc(callback, [obj]);
		}else {
			console.error("request mealServiceDietInfo api fail");
		}
	});					
}

/**
 * 학사일정 나이스 교육정보 개방 포털 OPEN API 호출 함수
 * @param: aptpOfcdcScCode(String): 시도교육청 코드
 * @param: sdSchulCode(String): 표준학교코드
 * @param: startDt(int): 시작일자(오늘날짜 - startDt)
 * @param: endDt(int): 종료일자(오늘날짜 + endDt)
 * @param: wrapper(Element): 화면 구성시 감싸는 div객체
 * @param: callback(function): data를 받을 callback 함수명을 선언
 */
function requestApiSchoolSchedule(atptOfcdcScCode, sdSchulCode, callback) {
	/*
	var startDt = 28;
	var endDt = 27;
	
	var formDt = new Date();
	var toDt = new Date();
	formDt.setDate( formDt.getDate() - startDt );
	toDt.setDate( toDt.getDate() + endDt );
	*/
	
	var now = new Date();
	var formDt = new Date(now.getFullYear(), now.getMonth() - 1, 1);
	var toDt = new Date(now.getFullYear(), now.getMonth() + 2, 0);
	var diff = ((toDt - formDt) / (1000 * 60 * 60 * 24)) + 1;
	
	var aaFromYmd = dateFormat(formDt, "");
	var aaToYmd = dateFormat(toDt, "");
	
	// api 요청
	var params = {    sdSchulCode : sdSchulCode
					, atptOfcdcScCode : atptOfcdcScCode
					, aaFromYmd : aaFromYmd
					, aaToYmd : aaToYmd
				}
	var contextPath = window.location.origin;
	var neisUrl;
	
	$.ajax({
		type : 'post',
		url : contextPath + "/getSchoolScheduleApiUrl.do",
		data : params,
		async: false,
		success:function (data) {
			neisUrl = data;
		}
	})	
	
	$.get(neisUrl, function(res) {
		if( res != null && !$.isEmptyObject(res) ) {
			var result;
			if(typeof res == 'string'){
				result = JSON.parse(res)
			}else{
				result = res;
			}
			var obj = {
				aaFromYmd : aaFromYmd
				, aaToYmd : aaToYmd
				, diff : diff
				, res : result
			}
			callbackFunc(callback, [obj]); // 콜백함수 실행
			callbackFunc('setSchoolScheduleCalendar', [obj]); // 달력보기 fullcalendar.js
		}else {
			console.error("request SchoolSchedule api fail");
		}
	});	
}

//콜백함수
function callbackFunc(func, args) {
	$.fn.hasHorizontalScrollBar = function() {
		return this.get(0) ? this.get(0).scrollWidth > this.innerWidth() : false;
	}
	$.fn.hasVerticalScrollBar = function() {
		return this.get(0) ? this.get(0).scrollHeight > this.innerHeight() : false;
	}
	func = ( typeof func == "function" ) ? func : window[func];
	return func.apply(this, args || []);
}

/**
 * 급식식단 UI 설정하는 함수
 * @param: wrapper(Element): 급식식단 감싸는 div 객체
 * @param: mlsvFromYmd(String): 시작일자
 * @param: mlsvToYmd(String): 종료일자
 * @param: res(JSON): 급식정보 데이터
 */
 function setMealInfoUi(params) {
	var schulCode	 = params.schulCode;
	var wrapper	 = schulCode ? $("#mealInfoWrapper" + schulCode) : $("#mealInfoWrapper");
	
	var fromYmd	 = params.mlsvFromYmd;
	var toYmd	 = params.mlsvToYmd;
	var data	 = params.res;
	
	if( data != null && !$.isEmptyObject( data ) && !$.isEmptyObject(data.mealServiceDietInfo) ) {
		var listTotalCount = data.mealServiceDietInfo[0].head[0].list_total_count;
		var result = data.mealServiceDietInfo[0].head[1].RESULT;
		
		if( listTotalCount > 0 && result.CODE == "INFO-000") {
			wrapper.empty();
			
			var rows = data.mealServiceDietInfo[1].row;
			
			// 오늘 날짜 기준으로 rows 재정렬
			var nowDt = new Date();
			var baseDt = dateFormat(nowDt, "");
			
			var aArr = [];
			var bArr = [];
			$.each(rows, function(idx, row) {
				if( baseDt <= row.MLSV_YMD ) {
					aArr.push(row);
				}else {
					bArr.push(row);
				}
			});
			rows = $.merge(aArr, bArr);
			
			$.each(rows, function(idx, row) {
				var formattedDate = dateFormatKor( row.MLSV_YMD, '', '. ' );
				var formattedDate2 = dateFormatKor( row.MLSV_YMD, '', '-' );
				var dayName = getDayName(formattedDate2);
				var itemEl = $("<div/>", { class : "item" });
				var pEl = $("<p/>", { text : formattedDate + " " + dayName +" [" + row.MMEAL_SC_NM + "]"});
				itemEl.append(pEl);
				
				var ddishNmList = row.DDISH_NM.split("\n");
				var ulEl = $("<ul/>");
				
				$.each(ddishNmList, function(idx, ddishNm) {
					ulEl.append( "<li>" + ddishNm + "</li>" );
				});
				itemEl.append(ulEl);
				wrapper.append(itemEl);
			});
		}else {
			var msg = "교육정보개방포털에서 비공개된 자료로<br>급식정보가 없습니다.";
			var itemEl = $("<div/>", { class : "item" });
			var pEl = $("<p/>", { text : dateFormatKor(fromYmd, '', '. ') + " ~ " + dateFormatKor(toYmd, '', '. ') });
			itemEl.append(pEl);
		
			var spanEl = $("<span/>", {
				  class : "no_schedule"
				, html : msg
			});
			itemEl.append( spanEl );
			wrapper.append( itemEl );
		}
	}else {
		var msg = "교육정보개방포털에서 비공개된 자료로<br>급식정보가 없습니다.";
		var itemEl = $("<div/>", { class : "item" });
		var pEl = $("<p/>", { text : dateFormatKor(fromYmd, '', '. ') + " ~ " + dateFormatKor(toYmd, '', '. ') });
		itemEl.append(pEl);
	
		var spanEl = $("<span/>", {
			  class : "no_schedule"
			, html : msg
		});
		itemEl.append( spanEl );
		wrapper.append( itemEl );
	}
	
	//가로슬라이드
	wrapper.owlCarousel({
		loop:false,
		margin:10,
		nav:true,
		items:1,
		dots:false
	});
	wrapper.find(".item").mCustomScrollbar({theme:"dark-3"});
	
	/*
	if(wrapper.find('.owl-item').hasClass('active') && wrapper.find('.owl-item.active').find('.mCSB_container_wrapper').hasVerticalScrollBar()) {
		wrapper.find('.owl-item.active').find('.mCSB_container_wrapper').prop('tabIndex', 0);
	}else{
		wrapper.find('.owl-item.active').find('.mCSB_container_wrapper').prop('tabIndex', -1);
	}
	*/
	
	updateFocus(wrapper);
	
	wrapper.find('.owl-prev, .owl-next').click(function() {
		updateFocus(wrapper);
	});
	
 }


/**
 * 학사일정 UI 설정하는 함수
 * @param: fromYmd(String): 시작일자
 * @param: toYmd(String): 종료일자
 * @param: data(JSON): 학사일정정보 데이터
 */
function setSchoolScheduleUi(params) {
	var wrapper	 = $("#schoolScheduleWrapper");
	var fromYmd	 = params.aaFromYmd;
	var toYmd	 = params.aaToYmd;
	var data	 = params.res;
	var diff = params.diff;
	
	if( data != null && !$.isEmptyObject( data ) && !$.isEmptyObject( data.SchoolSchedule ) ) {
		var listTotalCount = data.SchoolSchedule[0].head[0].list_total_count;
		var result = data.SchoolSchedule[0].head[1].RESULT;
		
		wrapper.empty();
		
		if( listTotalCount > 0 && result.CODE == "INFO-000") {
			var rows = data.SchoolSchedule[1].row;
			
			var fromDate = new Date(dateFormatKor(fromYmd, '', '-'));
			var toDate = new Date(dateFormatKor(toYmd, '', '-'));
				
			var today = new Date();
			today = new Date(today.getFullYear(), today.getMonth(), today.getDate());
			
			// ----------------------------
			// 1) 앞으로: today ~ toDate
			// ----------------------------
			var forward = [];
			var cursorF = new Date(today.getTime());
			while (cursorF <= toDate) {
				var endF = new Date(cursorF.getTime());
				endF.setDate(cursorF.getDate() + 6);
				
				if (endF > toDate) {
					endF = new Date(toDate.getTime());
				}
				
				forward.push({
					fromDt: dateFormat(cursorF, ''),
					toDt: dateFormat(endF, '') 
				})
				
				cursorF = new Date(endF.getTime());
				cursorF.setDate(cursorF.getDate() + 1);
			}	
			
			// ----------------------------
			// 2) 뒤로: fromDate ~ (today-1)
			// ----------------------------
			var backward = [];
			var cursorB = new Date(today.getTime());
			cursorB.setDate(cursorB.getDate()-1);
			while (cursorB >= fromDate) {
				var startB = new Date(cursorB.getTime());
				startB.setDate(cursorB.getDate() - 6);
				
				if (startB < fromDate) {
					startB = new Date(fromDate.getTime());
				}
				
				backward.push({
					fromDt: dateFormat(startB, ''),
					toDt: dateFormat(cursorB, '') 
				})
				
				cursorB = new Date(startB.getTime());
				cursorB.setDate(cursorB.getDate() - 1);
			}
			// backward 정렬 	
			backward.sort(function(a, b) {
				return new Date(dateFormatKor(a.fromDt, '', '-')) -  new Date(dateFormatKor(b.fromDt, '', '-'))
			})
			
			// ----------------------------
			// 3) 합친 후 dom 그리기
			// ----------------------------			
			var titleList = $.merge(forward, backward);
			
			$.each(titleList, function(idx, item) {
				
				var fromFormattedDate = dateFormatKor( item.fromDt, '', '. ' );
				var toFormattedDate = dateFormatKor( item.toDt, '', '. ' );
				var fromFormattedDate2 = dateFormatKor( item.fromDt, '', '-' );
				var toFormattedDate2 = dateFormatKor( item.toDt, '', '-' );
				var fromDayName = getDayName(fromFormattedDate2);
				var toDayName = getDayName(toFormattedDate2);
				var itemEl = $("<div/>", { class : "item" });
				var pEl = $("<p/>", { text : fromFormattedDate + " " + fromDayName + " " + " ~ " + toFormattedDate + " " + toDayName});
				itemEl.append(pEl);
				var ulEl = $("<ul/>");
				$.each(rows, function(idx, row) {
					if(item.fromDt <= row.AA_YMD && row.AA_YMD <= item.toDt){
						var dayName = getDayName(dateFormatKor(row.AA_YMD));
						ulEl.append( $("<li/>", { text : dateFormatKor( row.AA_YMD, "mmdd", '. ' ) + " " + dayName + " - " + row.EVENT_NM}) );
					}
				});
				if(ulEl.children().length == 0){
					var spanEl = $("<span/>", {
						  class : "no_schedule"
						, text : '해당기간에 학사일정이 없습니다.'
					});
					ulEl.append( spanEl );
				}
				
				itemEl.append(ulEl);
				wrapper.append(itemEl);
			});
		} else {
			var msg = "학사일정이 없습니다.";
			var itemEl = $("<div/>", { class : "item" });
			var pEl = $("<p/>", { text : dateFormatKor(fromYmd, '', '. ') + " ~ " + dateFormatKor(toYmd, '', '. ') });
			itemEl.append(pEl);
		
			var spanEl = $("<span/>", {
				  class : "no_schedule"
				, text : msg
			});
			itemEl.append( spanEl );
			wrapper.append( itemEl );
		} 
	} else {
		var msg = "학사일정이 없습니다.";
		var itemEl = $("<div/>", { class : "item" });
		var pEl = $("<p/>", { text : dateFormatKor(fromYmd, '', '. ') + " ~ " + dateFormatKor(toYmd, '', '. ') });
		itemEl.append(pEl);
	
		var spanEl = $("<span/>", {
			  class : "no_schedule"
			, text : msg
		});
		itemEl.append( spanEl );
		wrapper.append( itemEl );
	}  

	//가로슬라이드
	wrapper.owlCarousel({
		loop:false,
		margin:10,
		nav:true,
		items:1,
		dots:false
	});
	wrapper.find(".item").mCustomScrollbar({theme:"dark-3"});
	
	/*
	if($('#schoolScheduleWrapper').find('.owl-item').hasClass('active') && $('#schoolScheduleWrapper').find('.owl-item.active').find('.mCSB_container_wrapper').hasVerticalScrollBar()) {
		$('#schoolScheduleWrapper').find('div.owl-item.active').find('.mCSB_container_wrapper').prop('tabIndex', 0);
	}else{
		$('#schoolScheduleWrapper').find('div.owl-item.active').find('.mCSB_container_wrapper').prop('tabIndex', -1);
	}
	*/
	
	updateFocus(wrapper);
	
	$('#schoolScheduleWrapper').find('.owl-prev, .owl-next').click(function() {
		updateFocus(wrapper);
	});
}

function updateFocus(wrapper) {
	var $items = wrapper.find('.owl-item');
	
	$items.each(function () {
		var $item = $(this);
		
		$item.attr('aria-hidden', 'true');
		$item.attr('inert', '');
		
		$item.find('.mCustomScrollbar, .mCustomScrollBox, .mCSB_container_wrapper').removeAttr('tabindex');
		
		$item.find('a, button, input, select, textarea, [tabindex]').each(function() {
			$(this).attr('tabindex', '-1');
		});
	});
	
	$items.filter('.active').each(function () {
		var $item = $(this);
		
		$item.removeAttr('aria-hidden');
		$item.removeAttr('inert');
		
		$item.find('.mCustomScrollbar, .mCustomScrollBox, .mCSB_container_wrapper').removeAttr('tabindex');
		$item.find('.mCSB_container').removeAttr('aria-hidden');
		$item.find('.mCSB_container').attr('tabindex', '0');
		
		$item.find('.mCSB_buttonUp, .mCSB_buttonDown, .mCSB_buttonLeft, .mCSB_buttonRight').attr('tabindex', '-1').attr('aria-hidden', 'true');
	});
}